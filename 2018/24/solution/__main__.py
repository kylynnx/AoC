from combat import Combat, Stalemate
from group_factory import GroupFactory
from team import Team


def main(filename: str) -> None:
    with open(filename) as f:
        content = f.read()

    groups = []
    group_factory = GroupFactory()
    team_descriptions = content.split("\n\n")

    for team_description in team_descriptions:
        team_name, groups_description = team_description.split(":\n")
        group_descriptions = [_.strip() for _ in groups_description.split("\n")]

        team = Team(team_name)
        for group_description in group_descriptions:
            groups.append(group_factory.assemble_group(team=team, group_description=group_description))

    combat = Combat(combatants=groups)

    unboosted_combat = combat.copy(boost=0, boosted_team=Team.IMMUNE_SYSTEM)
    while not unboosted_combat.finished:
        unboosted_combat.fight()

    victor = unboosted_combat.victor
    units_winning_army = unboosted_combat.get_team_size(victor)
    print(f"The winning army has {units_winning_army} units when the combat ends.")

    boost = 0
    remaining_units = 0

    while victor != Team.IMMUNE_SYSTEM:
        boost += 1
        boosted_combat = combat.copy(boost=boost, boosted_team=Team.IMMUNE_SYSTEM)

        try:
            while not boosted_combat.finished:
                boosted_combat.fight()
        except Stalemate:
            continue

        victor = boosted_combat.victor
        remaining_units = boosted_combat.get_team_size(Team.IMMUNE_SYSTEM)

    print(f"The Immune System needs a boost of {boost}. With that it wins with {remaining_units}.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
