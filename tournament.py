from ex3.creature_factories import FlameFactory, TransformFactory
from ex3.creature_factories import CreatureFactory
from ex4.tournament_strategies import BattleStrategy, StrategyError
from ex4.tournament_strategies import NormalStrategy, AgressiveStrategy


def tournament_battle(contestants: list[
                            tuple[CreatureFactory, BattleStrategy]
                            ]) -> None:
    print("*** Tournament ***")
    print(f"{len(contestants)} opponents involved\n")
    first_op: tuple[CreatureFactory, BattleStrategy] = contestants[0]
    second_op: tuple[CreatureFactory, BattleStrategy] = contestants[1]
    print("* Battle *")
    first_creature = first_op[0].creature_base()
    second_creature = second_op[0].creature_base()
    first_creature.describe()
    print(" vs.")
    second_creature.describe()
    print(" now fight!")
    try:
        first_op[1].act(first_creature)
    except StrategyError:
        print(f"Battle error, aborting tournament: Invalid Creature"
              f" '{first_creature._name}' for normal type of strategy")
    try:
        second_op[1].act(second_creature)
    except StrategyError:
        print(f"Battle error, aborting tournament: Invalid Creature"
              f" '{second_creature._name}' for aggressive type of strategy")


if __name__ == "__main__":
    print("Tournament 0 (basic)")
    flame_fac = FlameFactory()
    transform_fac = TransformFactory()
    normal = NormalStrategy()
    agressive = AgressiveStrategy()
    first_battle: list[tuple[CreatureFactory, BattleStrategy] |
                       tuple[CreatureFactory, BattleStrategy]
                       ] = [(flame_fac, normal), (transform_fac, agressive)]
    print("[ (Flameling+Normal), (Shiftling+Aggressive) ]")
    tournament_battle(first_battle)
    print("\nTournament 1 (error)")
    second_battle: list[tuple[CreatureFactory, BattleStrategy] |
                        tuple[CreatureFactory, BattleStrategy]
                        ] = [
                            (transform_fac, agressive), (flame_fac, agressive)
                            ]
    print("[ (Shiftling+Aggressive), (Flameling+Aggressive) ]")
    tournament_battle(second_battle)
