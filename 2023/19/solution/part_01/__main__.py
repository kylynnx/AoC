from final_type import FinalType
from gear import Gear
from workflow import Workflow
from workflow_factory import WorkflowFactory


def main(filename: str) -> None:
    with open(filename, "r") as _f:
        content = _f.read()
        workflow_strings, gear_strings = content.split("\n\n")

    gears = [Gear(_) for _ in gear_strings.split("\n")]

    for workflow in workflow_strings.split("\n"):
        WorkflowFactory.deserialize(workflow)

    start = Workflow.get("in")
    accepted = []

    for gear in gears:
        if start(gear) is FinalType.ACCEPTED:
            accepted.append(gear)

    print(f"The rating sum of the accepted parts is {sum([_.xmas for _ in accepted])}.")


if __name__ == "__main__":
    main("../../test.txt")
    main("../../input.txt")
