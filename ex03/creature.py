from abc import ABC, abstractmethod
import typing


class Creature(ABC):
    def __init__(self, name, type):
        self._name = name
        self._type = type

    @abstractmethod
    def attack(self):
        pass

    def describe(self):
        return print(f"{self._name} is a {self._type} Creature")


class Flameling(Creature):

    def attack(self):
        return print(f"{self._name} uses Ember")


class Pyrodon(Creature):
    def attack(self):
        return print(f"{self._name} uses Flamethrower")


class TransformCapability(ABC):
    pass

    def transform(self):
        pass

    def revert(self):
        pass


class Shiftling(Creature, TransformCapability):
    pass


class Morphagon(Creature, TransformCapability):
    pass


class CreatureFactory(ABC):
    pass

    @abstractmethod
    def creature_base(self):
        pass

    @abstractmethod
    def creature_evolve(self):
        pass
