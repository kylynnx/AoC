from elephant_supported_valve_system import ElephantSupportedValveSystem
from valve_system import ValveSystem
from valve_system_factory import ValveSystemFactory


def main(filename: str) -> None:
    factory = ValveSystemFactory()
    valve_system = factory.load(filename, system_type=ValveSystem)
    max_flow = valve_system.get_max_flow()
    print(f"The maximal flow working alone is {max_flow} units.")

    elephant_system = factory.load(filename, system_type=ElephantSupportedValveSystem)
    max_flow_with_elephant_support = elephant_system.get_max_flow()
    print(f"With the elephant's support the maximal flow is {max_flow_with_elephant_support} units.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
