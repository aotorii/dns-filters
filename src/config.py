from pathlib import Path

import yaml

from common.paths import SOURCES
from parsers.registry import get_parser


def load_config(path=SOURCES):
    config_path = Path(path)
    with config_path.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)
    return config


def create_parsers(config):
    parsers = []
    for source in config["sources"]:
        parser_class = get_parser(source["format"])
        parser = parser_class(
            source=source["name"],
            target=source.get("target", "REJECT"),
        )
        parsers.append(parser)
    return parsers
