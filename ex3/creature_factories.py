from abc import ABC, abstractmethod
import typing


class Creature(ABC):
    def __init__(self, name, type):
        self._name = name
        self._type = type

    @abstractmethod
    def attack(self) -> None:
        pass

    def describe(self) -> None:
        return print(f"{self._name} is a {self._type} type Creature")


class Flameling(Creature):

    def __init__(self) -> None:
        super().__init__("Flameling", "Fire")

    def attack(self):
        return print(f"{self._name} uses Ember!")


class Pyrodon(Creature):

    def __init__(self) -> None:
        super().__init__("Pyrodon", "Fire/Flying")

    def attack(self) -> None:
        return print(f"{self._name} uses Flamethrower!")


class TransformCapability(ABC):

    @abstractmethod
    def transform(self) -> None:
        pass

    @abstractmethod
    def revert(self) -> None:
        pass


class Shiftling(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Shiftling", "Normal")
        self._transform = False

    def attack(self) -> None:
        if self._transform is True:
            return print(f"{self._name} performs a boosted strike!")
        else:
            return print(f"{self._name} attacks normally.")

    def transform(self):
        self._transform = True
        return print(f"{self._name} shifts into a sharper form!")

    def revert(self) -> None:
        self._transform = False
        return print(f"{self._name} returns to normal.")


class Morphagon(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Morphagon", "Normal/Dragon")
        self._transform = False

    def attack(self):
        if self._transform is True:
            return print(f"{self._name} unleashes a devastating morph strike!")
        else:
            return print(f"{self._name} attacks normally.")

    def transform(self) -> None:
        self._transform = True
        return print(f"{self._name} morphs into a dragonic battle form!")

    def revert(self) -> None:
        self._transform = False
        return print(f"{self._name} stabilizes its form.")


class CreatureFactory(ABC):

    @abstractmethod
    def creature_base(self):
        pass

    @abstractmethod
    def creature_evolve(self):
        pass


class FlameFactory(CreatureFactory):
    def creature_base(self):
        return Flameling()

    def creature_evolve(self):
        return Pyrodon()


class TransformFactory(CreatureFactory):
    def creature_base(self):
        return Shiftling()

    def creature_evolve(self):
        return Morphagon()
