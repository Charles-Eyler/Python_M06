from ex3.creature_factories import FlameFactory, TransformFactory
from ex3.creature_factories import CreatureFactory
from ex4.tournament_strategies import BattleStrategy, StrategyError
from ex4.tournament_strategies import NormalStrategy, AgressiveStrategy
import typing


def tournament_battle(contestants: list[
                            tuple[CreatureFactory, BattleStrategy]
                            ]):
    print("*** Tournament ***")
    print(f"{len(contestants)} opponents involved\n")
    first_op: tuple[CreatureFactory, BattleStrategy] = contestants[0]
    second_op: tuple[CreatureFactory, BattleStrategy] = contestants[1]
    print("* Battle *")
    normal_creature = first_op[0].creature_base()
    agressive_creature = second_op[0].creature_base()
    normal_creature.describe()
    print(" vs.")
    agressive_creature.describe()
    print(" now fight!")
    try:
        first_op[1].act(normal_creature)
    except StrategyError:
        print(f"Battle error, aborting tournament: Invalid Creature"
              f" '{normal_creature._name}' for normal type of strategy")
    try:
        second_op[1].act(normal_creature)
    except StrategyError:
        print(f"Battle error, aborting tournament: Invalid Creature"
              f" '{agressive_creature._name}' for aggressive type of strategy")


if __name__ == "__main__":
    print("Tournament 0 (basic)")
    flame_fac = FlameFactory()
    transform_fac = TransformFactory()
    normal = NormalStrategy()
    agressive = AgressiveStrategy()
    first_battle: list[tuple[FlameFactory, NormalStrategy] |
                       tuple[TransformFactory, AgressiveStrategy]
                       ] = [(flame_fac, normal), (transform_fac, agressive)]
    print(first_battle)
    tournament_battle(first_battle)
