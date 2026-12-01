from attribute_range import AttributeRange
from range_gear import RangeGear
from range_workflow import RangeWorkflow
from range_workflow_factory import RangeWorkflowFactory


def main(filename: str) -> None:
    with open(filename, "r") as _f:
        content = _f.read()
        workflow_strings, _ = content.split("\n\n")

    for workflow in workflow_strings.split("\n"):
        RangeWorkflowFactory.deserialize(workflow)

    in_workflow = RangeWorkflow.get("in")
    start = RangeGear(
        x_range=AttributeRange(start=1, end=4001),
        m_range=AttributeRange(start=1, end=4001),
        a_range=AttributeRange(start=1, end=4001),
        s_range=AttributeRange(start=1, end=4001),
        target=None
    )
    accepted = in_workflow(start)
    accepted_combinations = sum([_.combinations for _ in accepted])
    print(f"In total {accepted_combinations} are accepted by the elves.")


if __name__ == "__main__":
    main("../../test.txt")
    main("../../input.txt")
