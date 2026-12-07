import re
from dis import name

from advent26.common import read_input

instructions: dict[str, Instruction] = dict()

class Instruction:
    def __init__(self, name, x: int|None, y: int|None):
        self.name = name
        self.x: int = x
        self.y: int = y

    def evaluate(self):
        pass

    def solve(self):
        pass

class RelativeInstruction(Instruction):
    def __init__(self, name, relative_to: str, rel_x: int, rel_y: int):
        super().__init__(name, None, None)
        self.relativeTo = relative_to
        self.rel_x = rel_x
        self.rel_y = rel_y
        self.parent: None|Instruction = None

    def evaluate(self):
        try:
            if self.parent is None:
                self.parent = instructions[self.relativeTo]
            if not( self.parent is None or self.parent.x is None):
                self.x = self.parent.x + self.rel_x
                self.y = self.parent.y + self.rel_y
        except KeyError:
            # Remember the elf's warning: There are unrelated instructions. This is one of them.
            pass

    def solve(self):
        if self.parent is None:
            self.parent = instructions[self.relativeTo]
        self.parent.solve()
        self.x = self.parent.x + self.rel_x
        self.y = self.parent.y + self.rel_y

class BetweenInstruction(Instruction):
    def __init__(self, name, one: str, other: str):
        super().__init__(name, None, None)
        self.one = one
        self.other = other
        self.one_instruction: None|Instruction = None
        self.other_instruction: None|Instruction = None

    def evaluate(self):
        try:
            if self.one_instruction is None:
                self.one_instruction = instructions[self.one]
            if self.other_instruction is None:
                self.other_instruction = instructions[self.other]
            if not (self.one_instruction.x is None or self.other_instruction.x is None):
                self.x = (self.one_instruction.x + self.other_instruction.x)//2
                self.y = (self.one_instruction.y + self.other_instruction.y)//2
        except KeyError:
            # Remember the elf's warning: There are unrelated instructions. This is one of them.
            pass

    def solve(self):
        if self.one_instruction is None:
            self.one_instruction = instructions[self.one]
        if self.other_instruction is None:
            self.other_instruction = instructions[self.other]
        self.one_instruction.solve()
        self.other_instruction.solve()
        self.x = (self.one_instruction.x + self.other_instruction.x)//2
        self.y = (self.one_instruction.y + self.other_instruction.y)//2


def part1(puzzle_input: list[str]) -> str:
    """
    >>> part1(["A is at 900,-450", "B is +2,-2 from A", "SHOVEL is between A and B"])
    '901,-451'
    """

    for line in puzzle_input:
        tokens = re.split(r"[ ,]", line)
        name = tokens[0]
        if "from" in tokens:
            # Example: C is -91,+60 from D
            instructions[name] = RelativeInstruction(name, tokens[5], int(tokens[2]), int(tokens[3]))
        elif "between" in tokens:
            #Example: D is between E and B
            instructions[name] = BetweenInstruction(name, tokens[3], tokens[5])
        elif "at" in tokens:
            #Example: A is at 10606,13707
            instructions[name] = Instruction(name, int(tokens[3]), int(tokens[4]))
        else:
            print("!!! Unexpected input:", line)


    # Simple solution: Iterate over the list until we found the shovel.
    # Optimize if needed: Walk the tree only once from leaves to top

    while True:
        for instruction in instructions.values():
            instruction.evaluate()
            if instruction.name == "SHOVEL" and not( instruction.x is None):
                return ""+str(instruction.x)+","+str(instruction.y)


def part2(puzzle_input: list[str]) -> str:
    """ What are the coordinates of "the giant X"?
    X itself refers to an instruction that is not given.
    We must be looking for something else here
    """
    for line in puzzle_input:
        tokens = re.split(r"[ ,]", line)
    name = tokens[0]
    if "from" in tokens:
        # Example: C is -91,+60 from D
        instructions[name] = RelativeInstruction(name, tokens[5], int(tokens[2]), int(tokens[3]))
    elif "between" in tokens:
        #Example: D is between E and B
        instructions[name] = BetweenInstruction(name, tokens[3], tokens[5])
    elif "at" in tokens:
        #Example: A is at 10606,13707
        instructions[name] = Instruction(name, int(tokens[3]), int(tokens[4]))
    else:
        print("!!! Unexpected input:", line)

    #riddle = instructions["X"] #Nope, cannot be resolved "the giant X" must be something else.
    riddle = instructions["SHOVEL"]
    riddle.solve()

    min_x = 99999999
    min_y = 99999988

    for instruction in instructions.values():
        if not(instruction.x is None):
            #print(instruction.name,": (",instruction.x,",",instruction.y,")")
            print(str(instruction.x),str(instruction.y))
            if instruction.x < min_x:
                min_x = instruction.x
            if instruction.y < min_y:
                min_y = instruction.y

    print ("Let's draw an image starting at",str(min_x),",",min_y) # Used Google Sheets. Not really an X there.

    return "No solution yet"

if __name__ == "__main__":

    input = read_input()
    print(part1(input))
    print(part2(input))
