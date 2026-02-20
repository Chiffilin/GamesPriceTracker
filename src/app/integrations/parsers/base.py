# integrations/parsers/base.py
from abc import ABC, abstractmethod
from collections.abc import Iterable

from app.schemas.dto.parsed_game import ParsedGame


class BaseParser(ABC):
    @abstractmethod
    def parse(self) -> Iterable[ParsedGame]:
        pass
