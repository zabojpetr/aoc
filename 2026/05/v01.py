import os
from pathlib import Path
import typing
import math
from functools import partial

os.chdir(Path(__file__).parent)

def microwave_add(number, actual_number):
    return actual_number * 10 + number

def microwave_mult(number, actual_number):
    return actual_number * number

def microwave_div(number, actual_number):
    return actual_number // number

def microwave_replace(old, new, actual_number):
    return int(str(actual_number).replace(old, new))

def microwave_oct(actual_number):
    return int(oct(actual_number)[2:])

def microwave_backspace(actual_number):
    return microwave_div(10, actual_number)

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

def dfs(ops:list, actual_number:int, remain_steps:int, numbers:set):
    if remain_steps == 0:
        numbers.add(actual_number)
        return numbers
    for op in ops:
        new_number = op(actual_number)
        dfs(ops, new_number, remain_steps-1,numbers)
        
    return numbers

def find_possible_numbers(ops: list, max_steps: int):
    numbers = set()
    for i in range(0,max_steps+1):
        nums = dfs(ops, 0, i, set())
        numbers = numbers.union(nums)
    return numbers
    

def main() -> None:
    N = 3
    with open("input.txt", "r") as fs:
        data = fs.readline()

    ops = parse_input(data)
    
    numbers = find_possible_numbers(ops, N)
    
    print(sum(numbers))

if __name__ == "__main__":
    main()