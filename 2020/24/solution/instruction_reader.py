class InstructionReader:
    @staticmethod
    def read(instructions_string: str) -> list[str]:
        instructions = []

        while instructions_string:
            instruction = instructions_string[0]
            instructions_string = instructions_string[1:]

            if instruction in ("n", "s"):
                instruction += instructions_string[0]
                instructions_string = instructions_string[1:]

            instructions.append(instruction)

        return instructions
