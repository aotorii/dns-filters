from common.models import Rule
from parsers.base import BaseParser
from parsers.registry import register_parser
from utils import is_valid_domain


@register_parser("wildcard")
class WildcardParser(BaseParser):
    def __init__(self, source="unknown"):
        self.source = source

    def parse(self, content: str) -> list[Rule]:
        rules = []
        seen = set()

        for line in content.splitlines():
            domain = line.split("#", 1)[0].strip().lower().rstrip(".")
            if not domain or domain.startswith("#"):
                continue

            rule_type = "DOMAIN"
            if domain.startswith("*."):
                domain = domain[2:]
                rule_type = "DOMAIN-SUFFIX"
            if not is_valid_domain(domain):
                continue

            key = (rule_type, domain)
            if key in seen:
                continue

            seen.add(key)
            rules.append(
                Rule(
                    type=rule_type,
                    value=domain,
                    source=self.source,
                )
            )
        return rules
