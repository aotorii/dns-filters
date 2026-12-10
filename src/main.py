from common.paths import FILTERS
from exporter import MihomoYamlExporter
from runner import run_parsers


def main():
    results = run_parsers()
    exporter = MihomoYamlExporter()
    for source, rules in results.items():
        output_path = FILTERS / f"{source}.yaml"
        exporter.export(rules, output_path)
        print(f"Generated: {output_path}")


if __name__ == "__main__":
    main()
