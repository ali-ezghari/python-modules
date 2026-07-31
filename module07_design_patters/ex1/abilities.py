from abc import ABC, abstractmethod
from ..ex0.ceatures import Creature


class HealCapability(ABC):
    @abstractmethod
    def heal(target: str = "itself") -> str:
        pass


class TransformCapability(ABC):
    @abstractmethod
    def transform() -> str:
        pass

    @abstractmethod
    def revert() -> str:
        pass


class Sproutling(Creature, HealCapability):
    pass