import os
from pathlib import Path
import typing
import math

os.chdir(Path(__file__).parent)

def execute_step(code: str, position: int, repeating_sequence: str):
    steps = 0
    for _ in range(len(repeating_sequence)):
        position = (position + 1)%len(repeating_sequence)
        steps += 1
        if repeating_sequence[position] == code:
            return (steps, position)
    raise Exception(f"Code '{code}' not found after {len(repeating_sequence)} steps.")

def run_program(program: str , repeating_sequence: str = "roygbv"):
    steps = 0
    position = 0
    for c in program:
        s, position = execute_step(c, position, repeating_sequence)
        steps += s
    return steps

def main() -> None:

    with open("input.txt", "r") as fs:
        program = fs.readline().strip()

    steps = run_program(program)


    print("Total steps:",steps)



if __name__ == "__main__":
    main()