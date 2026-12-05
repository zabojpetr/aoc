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


def counter(data: str):
    counts = {}
    for c in data:
        if c not in counts:
            counts[c] = 0
        counts[c] += 1 
    return counts

def find_next_char(counts: dict, last_position: str, repeating_sequence:str):
    sp = repeating_sequence.index(last_position) + 1
    seq = repeating_sequence[sp:] + repeating_sequence[:sp]
    next_char = ""
    next_steps = 0
    
    for k in counts:
        i = seq.index(k) + 1
        if i > next_steps:
            next_steps = i
            next_char = k
            
    return next_char

def rearange_program(program: str, repeating_sequence: str = "roygbv"):
    counts = counter(program)
    last_position = "r"
    new_program = ""
    
    while(len(counts) > 0):
        next_char = find_next_char(counts, last_position, repeating_sequence)
        new_program += next_char*counts[next_char]
        last_position = next_char
        counts.pop(next_char)
    return new_program

def main() -> None:

    with open("input.txt", "r") as fs:
        program = fs.readline().strip()

    new_program = rearange_program(program)
    steps = run_program(new_program)


    print("Total steps:",steps)



if __name__ == "__main__":
    main()