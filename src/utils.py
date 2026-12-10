import ipaddress


def is_valid_domain(domain: str) -> bool:
    try:
        ipaddress.ip_address(domain)
        return False
    except ValueError:
        pass

    if not domain or len(domain) > 253:
        return False

    return True
