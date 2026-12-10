from pathlib import Path

import yaml


class MihomoYamlExporter:
    def export(self, rules, output_path):
        payload = []
        for rule in rules:
            line = f"{rule.type},{rule.value},{rule.target}"
            payload.append(line)
        data = {"payload": payload}
        output_path = Path(output_path)
        output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )
        with output_path.open("w", encoding="utf-8") as file:
            yaml.safe_dump(
                data,
                file,
                allow_unicode=True,
                sort_keys=False,
            )
