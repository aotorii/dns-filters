import requests

from common.paths import SOURCES
from config import create_parsers, load_config


def download_source(url: str) -> str:
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response.text


def run_parsers(config_path=SOURCES):
    config = load_config(config_path)
    parsers = create_parsers(config)
    results = {}
    for source, parser in zip(config["sources"], parsers):
        try:
            content = download_source(source["url"])
            rules = parser.parse(content)
            results[parser.source] = rules
        except Exception as e:
            print(f"Failed to process {parser.source}: {e}")
            continue

    return results
