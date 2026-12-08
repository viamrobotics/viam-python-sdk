from threading import RLock
from typing import Dict, List, Tuple, Type, TypeVar, Union

from viam.logging import getLogger
from viam.proto.common import ResourceName
from viam.resource.base import ResourceBase
from viam.resource.multi_api import MultiAPIResource
from viam.resource.registry import Registry

from ..components.component_base import ComponentBase
from ..errors import DuplicateResourceError, ResourceNotFoundError
from ..services.service_base import ServiceBase

LOGGER = getLogger(__name__)
ResourceType = TypeVar("ResourceType", bound=ResourceBase)


class ResourceManager:
    """
    Registry containing all components registered to this server.
    """

    resources: Dict[ResourceName, ResourceBase]
    _short_to_long_name: Dict[str, List[ResourceName]]
    _groups: Dict[ResourceName, Tuple[ResourceName, ...]]
    _owners: Dict[ResourceName, Union[ResourceBase, MultiAPIResource]]
    _lock: RLock

    def __init__(self, components: List[ResourceBase] = []) -> None:
        self._lock = RLock()
        self.resources = {}
        self._short_to_long_name = {}
        self._groups = {}
        self._owners = {}
        for component in components:
            self.register(component)

    def register(self, resource: Union[ResourceBase, MultiAPIResource]):
        """
        Register a new resource with the registry.
        Resources may not have the same name.
        If a resource is remote and the short name is unique, save a short name version.

        A resource that serves several APIs is registered under each of them, and is later removed and closed as one.

        Raises:
            DuplicateResourceError: Error if attempting to register resource
                                     with the name of an existing resource
            ResourceNotFoundError: Raised if the API of the resource is not registered
            TypeError: Raised if a ``MultiAPIResource`` serves an API with an object that does not implement it

        Args:
            resource (ResourceBase | MultiAPIResource): The resource to register
        """
        rnames: Dict[ResourceName, ResourceBase] = {}
        if isinstance(resource, MultiAPIResource):
            for api in resource.apis:
                sub = resource.resource_for_api(api)
                resource_type = Registry.lookup_api(api).resource_type
                if sub is None or not isinstance(sub, resource_type):
                    raise TypeError(
                        f"Resource {resource.name!r} does not implement {api}: {type(sub).__name__} is not a {resource_type.__name__}"
                    )
                rn = ResourceName(namespace=api.namespace, type=api.resource_type, subtype=api.resource_subtype, name=resource.name)
                rnames[rn] = sub
        else:
            Registry.lookup_api(resource.API)  # confirm the API is registered in Registry

            _BaseClasses = (ResourceBase, ComponentBase, ServiceBase)
            for subtype in resource.__class__.mro():
                if subtype in _BaseClasses:
                    continue
                if hasattr(subtype, "get_resource_name"):
                    rn = subtype.get_resource_name(resource.name)  # type: ignore
                    rnames[rn] = resource
        for rn in rnames:
            if ":" in rn.name:
                short_name = rn.name.split(":")[-1]
                if short_name in self._short_to_long_name and rn not in self._short_to_long_name[short_name]:
                    self._short_to_long_name[short_name].append(rn)
                elif short_name not in self._short_to_long_name:
                    self._short_to_long_name[short_name] = [rn]

        if rnames.keys() & self.resources.keys():
            raise DuplicateResourceError(resource.name)

        with self._lock:
            self.resources.update(rnames)
            group = tuple(rnames.keys())
            for rn in group:
                self._groups[rn] = group
                self._owners[rn] = resource

    def get_resource(self, of_type: Type[ResourceType], name: ResourceName) -> ResourceType:
        """
        Return a resource from the registry.
        If a unique short name version is given, return a remote resource with the name.

        Args:
            of_type (Type[ResourceType]): The type of the resource
            name (viam.proto.common.ResourceName): The name of the resource

        Raises:
            ResourceNotFoundError: Error if resource with the given type
                                    and name does not exist in the registry

        Returns:
            ResourceType: The resource
        """
        with self._lock:
            resource = self.resources.get(name, None)
            if resource and isinstance(resource, of_type):
                return resource

            if name.name in self._short_to_long_name and len(self._short_to_long_name[name.name]) == 1:
                return self.get_resource(of_type, self._short_to_long_name[name.name][0])
            raise ResourceNotFoundError(name.subtype, name.name)

    def owner_of(self, name: ResourceName) -> Union[ResourceBase, MultiAPIResource]:
        """Get the resource that was registered under the given name.

        For a resource serving a single API this is the resource itself. For one serving several APIs, any of its
        names returns the same ``MultiAPIResource``.

        Args:
            name (viam.proto.common.ResourceName): One of the names of the resource

        Raises:
            ResourceNotFoundError: Raised if no resource is registered under that name

        Returns:
            ResourceBase | MultiAPIResource: The resource as it was registered
        """
        with self._lock:
            owner = self._owners.get(name, self.resources.get(name))
            if owner is None:
                raise ResourceNotFoundError(name.subtype, name.name)
            return owner

    async def remove_resource(self, name: ResourceName):
        """Remove the resource with the specified ```ResourceName```.

        A resource registered under several names (one per API it serves) is closed once and removed under all of them.

        Args:
            name (viam.proto.common.ResourceName): The ResourceName of the resource
        """
        with self._lock:
            names = self._groups.get(name, (name,))
            try:
                owner = self._owners.get(name)
                if owner is None:
                    owner = self.resources[name]
                await owner.close()
            finally:
                for rn in names:
                    self.resources.pop(rn, None)
                    self._groups.pop(rn, None)
                    self._owners.pop(rn, None)

    async def close(self):
        """Close the resourcce manager by removing all resources.
        Please note that any errors will not raise an exception. Errors will still be logged."""
        rns = [key for key in self.resources.keys()]
        with self._lock:
            for rn in rns:
                if rn not in self.resources:
                    # already removed along with another name of the same resource
                    continue
                try:
                    await self.remove_resource(rn)
                except Exception as e:
                    LOGGER.error(f"Error while closing {rn.name}:", e)

    def _resource_by_name_only(self, name: str) -> ResourceBase:
        for rname, resource in self.resources.items():
            if rname.name == name:
                return resource
        raise ResourceNotFoundError("resource", name)
