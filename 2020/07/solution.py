from networkx import DiGraph, has_path, topological_sort


def main(filename: str) -> None:
    with open(filename) as f:
        rules = [_.strip() for _ in f.readlines()]

    recipes = {}

    graph = DiGraph()
    for rule in rules:
        recipe = []
        source, targets = rule.split(" bags contain ")

        if "no other bags" in targets:
            recipes[source] = recipe
            continue

        for target in targets.split(", "):
            target_bag = " ".join(target.split(" ")[1:-1])
            amount = int(target.split(" ")[0])
            graph.add_edge(source, target_bag)
            recipe.append((target_bag, amount))

        recipes[source] = recipe

    can_contain_shiny_gold = sum(has_path(graph, _, "shiny gold") for _ in graph.nodes) - 1
    print(f"A total of {can_contain_shiny_gold} bags can contain a shiny gold bag.")

    contained = {}
    nodes = list(topological_sort(graph))
    nodes.reverse()

    for node in nodes:
        contains = sum(amount * (contained[name] + 1) for name, amount in recipes[node])
        contained[node] = contains

    bags_contained_by_shiny_gold = contained["shiny gold"]
    print(f"The shiny gold bag must contain {bags_contained_by_shiny_gold} bags.")


if __name__ == "__main__":
    main("test_small.txt")
    main("test_large.txt")
    main("input.txt")
