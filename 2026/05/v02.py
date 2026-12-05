import os
from pathlib import Path
import typing
import math
from functools import partial

os.chdir(Path(__file__).parent)

def microwave_add(number, actual_number):
    new_number = actual_number * 10 + number
    return new_number if new_number <= 9999 else actual_number

def microwave_mult(number, actual_number):
    new_number = actual_number * number
    return new_number if new_number <= 9999 else actual_number

def microwave_div(number, actual_number):
    new_number = actual_number // number
    return new_number if new_number <= 9999 else actual_number

def microwave_replace(old, new, actual_number):
    new_number = int(str(actual_number).replace(old, new))
    return new_number if new_number <= 9999 else actual_number

def microwave_oct(actual_number):
    new_number = int(oct(actual_number)[2:])
    return new_number if new_number <= 9999 else actual_number

def microwave_backspace(actual_number):
    new_number = microwave_div(10, actual_number)
    return new_number if new_number <= 9999 else actual_number

def parse_input(data: str):
    ops = []
    str_ops = data.strip().split(" ")
    for str_op in str_ops:
        str_op = str_op.strip("[]")
        if str_op[0] == "*":
            ops.append(partial(microwave_mult,int(str_op[1:])))
        elif str_op[0] == "/":
            ops.append(partial(microwave_div,int(str_op[1:])))
        elif str_op == "oct":
            ops.append(microwave_oct)
        elif str_op == "bksp":
            ops.append(microwave_backspace)
        elif "->" in str_op:
            n1, n2 = str_op.split("->")
            ops.append(partial(microwave_replace,n1,n2))
        else:
            try:
                ops.append(partial(microwave_add,int(str_op)))
            except Exception as e:
                raise Exception("Unsupported microwave operation")
    return ops

def dfs(ops:list, actual_number:int):
    numbers = set()
    for op in ops:
        new_number = op(actual_number)
        numbers.add(new_number)
        
    return numbers

def find_possible_numbers(ops: list):
    numbers = set([0])
    queue = set([0])
    while len(queue) > 0:
        nums:set = dfs(ops, queue.pop())
        queue.update(nums.difference(numbers))
        numbers.update(nums)
    return numbers

def main() -> None:
    with open("input.txt", "r") as fs:
        data = fs.readline()

    ops = parse_input(data)
    
    numbers = find_possible_numbers(ops)
    
    print(sum(numbers))

if __name__ == "__main__":
    main()