# rs-ctrl

A tool for setting sensor options of [RealSense cameras](https://realsenseai.com/).

This software is currently in early stages. The command line interface, the file format and the console output may change in the future.

## Usage

The configuration needs to be specified as a JSON file:

```json
{
  "device": 0,
  "sensor": 0,
  "options": {
    "emitter_enabled": 1,
    "exposure": 1000,
    "gain": 16
  }
}
```

The properties `device` and `sensor` are the numeric device and sensor id. Possible keys for `options` are defined [here](https://intelrealsense.github.io/librealsense/python_docs/_generated/pyrealsense2.option.html#pyrealsense2.option). The values are sensor specific and some keys might not be supported at all by a particular sensor.

Now, pass the JSON configuration file into `rs-ctrl`:

```
pipenv run python rs-ctrl.py -v example.json
```

(The `-v` option provides more verbose output.)

# License

Copyright (c) 2025 IMAGINARY gGmbH, Licensed under the MIT license (see LICENSE).
