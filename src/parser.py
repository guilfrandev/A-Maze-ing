from typing import Any


def read_file(filepath: str) -> list[str]:
    try:
        with open(filepath, "r") as file:
            return file.readlines()
    except OSError as error:
        raise ValueError(f"Error trying read the file: {error}")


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


def convert_parameters(parameters: dict[str, str]) -> dict[str, Any]:
    converted: dict[str, Any] = {}
    try:
        converted["HEIGHT"] = int(parameters["HEIGHT"])
    except ValueError:
        raise ValueError("Height must be a int")
    try:
        converted["WIDTH"] = int(parameters["WIDTH"])
    except ValueError:
        raise ValueError("WIDTH must be a int")
    if converted["HEIGHT"] <= 0 or converted["WIDTH"] <= 0:
        raise ValueError("Height and Width must be bigger than 0")
    text_perfect = parameters["PERFECT"].lower()
    if text_perfect == "false":
        converted["PERFECT"] = False
    elif text_perfect == "true":
        converted["PERFECT"] = True
    else:
        raise ValueError("Perfect must be True or False")
    converted["OUTPUT_FILE"] = parameters["OUTPUT_FILE"]
    for key in ("ENTRY", "EXIT"):
        parts = parameters[key].split(",")
        if len(parts) != 2:
            raise ValueError(f"{key} must be 2 coords")
        try:
            x = int(parts[0].strip())
            y = int(parts[1].strip())
            converted[key] = (x, y)
        except ValueError:
            raise ValueError(f"Error converting coords from {key}")
    if "SEED" in parameters:
        converted["SEED"] = parameters["SEED"]
    else:
        converted["SEED"] = None
    return converted


def parse_config(filepath: str) -> dict[str, Any]:
    lines = read_file(filepath)
    config = clean_line(lines)
    check_parameters(config)
    return convert_parameters(config)
