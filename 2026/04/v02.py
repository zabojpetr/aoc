import os
from pathlib import Path
import typing
import math

os.chdir(Path(__file__).parent)

def parse_input(data: typing.List[str]):
    lines = []
    for row in data:
        row = row.strip()
        if len(row) == 0:
            continue
        lines.append(row)
    return ["".join(lines)]

def is_valid(barcode: str, num_instruction: int):
    instructions = ["?"]*num_instruction
    for i, c in enumerate(barcode):
        instruction_possition = i%num_instruction
        if c == "?":
            continue
        if (instructions[instruction_possition] == "?" 
            or instructions[instruction_possition] == c):
            instructions[instruction_possition] = c
        else:
            return False
    return True

def get_num_instructions_for_barcode(barcode: str):
    for i in range(1,len(barcode)+1):
        if is_valid(barcode, i):
            return i
    raise Exception("Nenalezen validní počet instrukcí!")
        
    

def main() -> None:

    with open("input.txt", "r") as fs:
        data = fs.readlines()
        
    data = parse_input(data)

    num_instructions = sum(map(get_num_instructions_for_barcode, data))
    
    print(num_instructions)
    


if __name__ == "__main__":
    main()