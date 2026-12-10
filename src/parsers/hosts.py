import ipaddress

from common.models import Rule
from parsers.base import BaseParser
from parsers.registry import register_parser
from utils import is_valid_domain


@register_parser("hosts")
class HostsParser(BaseParser):
    BLOCK_IPS = {
        "0.0.0.0",
        "127.0.0.1",
    }
    EXCLUDED_DOMAINS = {
        "localhost",
        "localhost.localdomain",
        "local",
        "broadcasthost",
    }

    def __init__(self, source="unknown", target="REJECT"):
        self.source = source
        self.target = target

    def parse(self, content: str) -> list[Rule]:
        rules = []
        seen = set()
        for line in content.splitlines():
            line = line.strip().split("#", 1)[0].strip()
            if not line or line.startswith("#"):
                continue

            parts = line.split()
            if len(parts) < 2:
                continue

            ip = parts[0]
            try:
                ipaddress.ip_address(ip)
            except ValueError:
                continue

            if ip not in self.BLOCK_IPS:
                continue

            for domain in parts[1:]:
                domain = domain.lower().rstrip(".")
                if domain in self.EXCLUDED_DOMAINS:
                    continue

                if not is_valid_domain(domain):
                    continue

                if domain in seen:
                    continue

                seen.add(domain)
                rules.append(
                    Rule(
                        type="DOMAIN",
                        value=domain,
                        source=self.source,
                        target="REJECT",
                    )
                )
        return rules
