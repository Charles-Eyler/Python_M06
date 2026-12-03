from ex3.creature_factories import CreatureFactory, TransformFactory


transform_fac = TransformFactory()


def creature_transformation(factory: CreatureFactory):
    print("Testing creature with transform capability:")
    base_creature = factory.creature_base()
    evolved_creature = factory.creature_evolve()
    print(" base:")
    base_creature.describe()
    base_creature.attack()
    base_creature.transform()
    base_creature.attack()
    base_creature.revert()
    print(" evolved:")
    evolved_creature.describe()
    evolved_creature.attack()
    evolved_creature.transform()
    evolved_creature.attack()
    evolved_creature.revert()


if __name__ == "__main__":
    creature_transformation(transform_fac)
