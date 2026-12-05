import os
from pathlib import Path
import typing
import math
from collections import namedtuple
from itertools import compress

Square = namedtuple("Square", ["x", "y", "side"])

os.chdir(Path(__file__).parent)

def parse_input(data: typing.List[str]):
    map = []
    for row in data:
        map_row = []
        row = row.strip()
        if len(row) == 0:
            continue
        for c in row:
            if c == "#":
                map_row.append(True)
            else:
                map_row.append(False)
        map.append(map_row)
    return map

def is_square(mapa: list[list[bool]], square: Square):
    max_y = len(mapa)
    max_x = len(mapa[0]) if max_y > 0 else 0
    if square.x + square.side >= max_x:
        return False
    
    if square.y + square.side >= max_y:
        return False
    
    return (
        mapa[square.x][square.y]
        and mapa[square.x + square.side][square.y]
        and mapa[square.x][square.y + square.side]
        and mapa[square.x + square.side][square.y + square.side]
    )

def find_squares(mapa: list[list[bool]]):
    max_y = len(mapa)
    max_x = len(mapa[0]) if max_y > 0 else 0
    squares = set()
    
    for i in range(max_x):
        for j in range(max_y):
            max_side = max(max_x - i, max_y - j)
            sqs = [Square(i,j,side) for side in range(1,max_side)]
            is_sqs = [is_square(mapa, s) for s in sqs]
            new_sqs = set(compress(sqs, is_sqs))
            squares = squares.union(new_sqs)
    return squares
    

def main() -> None:

    with open("input.txt", "r") as fs:
        data = fs.readlines()

    mapa = parse_input(data)
    squares = find_squares(mapa)

    print("Result:", len(squares))



if __name__ == "__main__":
    main()