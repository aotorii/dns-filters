from parsers.base import BaseParser

PARSER_REGISTRY = {}


def register_parser(name: str):
    def decorator(parser_class):
        if not issubclass(parser_class, BaseParser):
            raise TypeError(f"{parser_class.__name__} must inherit BaseParser.")

        PARSER_REGISTRY[name] = parser_class
        return parser_class

    return decorator


def get_parser(name: str):
    parser_class = PARSER_REGISTRY.get(name)
    if parser_class is None:
        raise ValueError(f"Unknown parser: {name}")

    return parser_class
