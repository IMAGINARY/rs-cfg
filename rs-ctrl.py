import argparse
import sys
import json
import pyrealsense2 as rs

# TODOS:
#  - Add support for filtering devices and sensors by device/sensor info (e.g. serial number, sensor type, etc.)
#  - Add command line options for
#    - Listing available devices (--list-devices)
#    - Listing available sensors of a device (--list-sensors device_index)
#    - Listing all options of a sensor, including min, max and current values as well as
#      a human readable decription, if available via the API (--list-options device_index:sensor_index)
#    - Proper verbose mode that prints which options have been set on which device sensor (-v, --verbose)

print_verbose = lambda *args: None


def main():
    global print_verbose

    parser = argparse.ArgumentParser("rs-ctrl")
    parser.add_argument(
        "FILE",
        help="the JSON configuration file containing the ReaslSense sensor options; skip or use - for STDIN",
        nargs="?",
        default="-",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        help="output which options are applied to which sensors of which devices",
        action="store_true",
    )
    args = parser.parse_args()

    print_verbose = print if args.verbose else lambda *args: None

    if args.FILE == "-":
        process_config_file(sys.stdin)
    else:
        with open(args.FILE) as config_file:
            process_config_file(config_file)


def process_config_file(config_file):
    config_json = json.load(config_file)
    if type(config_json) is list:
        apply_configs(config_json)
    else:
        apply_config(config_json)


def apply_configs(configs):
    for config in configs:
        apply_config(config)


def apply_config(config):
    print_verbose(config)

    ctx = rs.context()

    devices = [d for d in ctx.devices]
    device = devices[config["device"]]

    sensors = [s for s in device.query_sensors()]
    sensor = sensors[config["sensor"]]

    for key, value in config["options"].items():
        rs_option_key = getattr(rs.option, key)
        old_value = sensor.get_option(rs_option_key)
        sensor.set_option(rs_option_key, value)
        print_verbose(
            "{key}: {value} (was {old_value})".format(
                key=key, value=value, old_value=old_value
            )
        )


if __name__ == "__main__":
    main()
