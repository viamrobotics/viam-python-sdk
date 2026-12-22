# multi_api_module

This is an example of a module whose models each serve more than one API as a single resource: one config entry, one instance, one lifecycle.

`main.py` has two models:

- `viam:multi-api-example:camera-sensor` is one class that inherits both `Sensor` and `Camera`. The two APIs share no conflicting methods, so the class implements both directly. `EasyResource` on its own registers a model under one API; `multi_api=True` on the class registers it under both.
- `viam:multi-api-example:camera-imu` is a camera and a movement sensor. Both APIs define `get_properties` with different return types, so one class cannot implement both. One `Device` holds the state and behavior, each API gets its own small class that forwards to it, and `compose` joins them. It is registered with `Registry.register_multi_api`.

  `do_command` and `get_status` reach a multi-API resource through one object only, the one serving its first API. So `Device` implements them once and both API classes forward to it, which lets a command use the behavior of both APIs.

## Using a multi-API resource

Each resource is configured once (see `config.json`), under any one of its APIs. viam-server then serves it under all of them, and the usual per-API getters work:

```python
camera = Camera.from_robot(machine, "combo")
sensor = Sensor.from_robot(machine, "combo")
```

You can also get the resource by name alone and ask for an API:

```python
from viam.resource import apis_of, as_type, named_from_provider

combo = named_from_provider(machine, "combo")
print(apis_of(combo))  # rdk:component:camera, rdk:component:sensor
camera = as_type(combo, Camera)
sensor = as_type(combo, Sensor)
```

A viam-server from before multi-API support serves the resource only under the API in its config.

## Run with viam-server

Add this module to a machine as a local module with `main.py` as its executable (or a wrapper script that runs it in your virtualenv), then add the two components from `config.json`.
