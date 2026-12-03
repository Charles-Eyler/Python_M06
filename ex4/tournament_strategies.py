from ex3.creature_factories import TransformFactory
from ex3.creature_factories import CreatureFactory
from abc import ABC, abstractmethod


class StrategyError(Exception):
    pass


class BattleStrategy(ABC):

    @abstractmethod
    def is_valid(self, creature) -> bool:
        pass

    def act(self, creature) -> None:
        pass


class NormalStrategy(BattleStrategy):

    def is_valid(self, creature) -> bool:
        return isinstance(creature, CreatureFactory)

    def act(self, creature) -> None:
        if self.is_valid(creature) is True:
            creature.attack()
        else:
            raise StrategyError


class AgressiveStrategy(BattleStrategy):

    def is_valid(self, creature) -> bool:
        return isinstance(creature, TransformFactory)

    def act(self, creature) -> None:
        if self.is_valid(creature) is True:
            creature.tranform()
            creature.attack()
            creature.revert()
        else:
            raise StrategyError
