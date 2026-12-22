from typing import Any


# Read the file and return its contents as a list of strings.
def read_file(filepath: str) -> list[str]:
    try:
        with open(filepath, "r") as file:
            return file.readlines()
    except OSError as error:
        raise ValueError(f"Error trying read the file: {error}")


# Parse the file lines into a dict, ignoring blank lines and
# comments, and checking for duplicate keys.
def clean_line(lines: list[str]) -> dict[str, str]:
    config: dict[str, str] = {}
    for line in lines:
        line = line.strip()
        if not line or line[0] == "#":
            continue
        if "=" not in line:
            raise ValueError("None found '='")
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()
        if not key:
            raise ValueError("Key empty")
        if not value:
            raise ValueError("Value empty")
        if key in config:
            raise ValueError("Key duplicated")
        config[key] = value
    return config


# Convert parameter values to their expected data types and validate them.
def check_parameters(parameters: dict[str, str]) -> None:
    mandatory: list[str] = ["WIDTH",
                            "HEIGHT",
                            "ENTRY",
                            "EXIT",
                            "OUTPUT_FILE",
                            "PERFECT"]
    for parameter in mandatory:
        if parameter not in parameters:
            raise ValueError(f"Not found parameter: {parameter}")


# Convert the parameters into the correct type
def convert_parameters(parameters: dict[str, str]) -> dict[str, Any]:
    try:
        height, width = int(parameters["HEIGHT"]), int(parameters["WIDTH"])
        entry = tuple(map(int, parameters["ENTRY"].split(",")))
        out = tuple(map(int, parameters["EXIT"].split(",")))
    except ValueError:
        raise ValueError("Invalid integer in dimensions or coordinates")
    if height <= 0 or width <= 0:
        raise ValueError("Height and Width must be bigger than 0")
    if len(entry) != 2 or len(out) != 2:
        raise ValueError("Entry and Exit must have 2 coords")
    if (perfect := parameters["PERFECT"].lower()) not in ("true", "false"):
        raise ValueError("Perfect must be True or False")
    return {
        "WIDTH": width,
        "HEIGHT": height,
        "ENTRY": entry,
        "EXIT": out,
        "OUTPUT_FILE": parameters["OUTPUT_FILE"],
        "PERFECT": perfect == "true"
    }


def parse_config(filepath: str) -> dict[str, Any]:
    lines = read_file(filepath)
    config = clean_line(lines)
    check_parameters(config)
    return convert_parameters(config)
