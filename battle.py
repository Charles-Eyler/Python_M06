from ex3.creature_factories import FlameFactory, TransformFactory
from ex3.creature_factories import CreatureFactory


flame_fac = FlameFactory()
transform_fac = TransformFactory()


def show_case(factory: CreatureFactory) -> None:
    print("Testing factory")
    base_creature = factory.creature_base()
    evolved_creature = factory.creature_evolve()
    base_creature.describe()
    base_creature.attack()
    evolved_creature.describe()
    evolved_creature.attack()
    print()


def battle_royale(flame: FlameFactory, trans: TransformFactory):
    print("Testing battle")
    base_flame = flame.creature_base()
    base_trans = trans.creature_base()
    base_flame.describe()
    print("vs.")
    base_trans.describe()
    print("fight!")
    base_flame.attack()
    base_trans.attack()


if __name__ == "__main__":
    show_case(flame_fac)
    show_case(transform_fac)
    battle_royale(flame_fac, transform_fac)
