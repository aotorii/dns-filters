from abc import ABC, abstractmethod

from common.models import Rule


class BaseParser(ABC):
    @abstractmethod
    def parse(self, content: str) -> list[Rule]: ...
