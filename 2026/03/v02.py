import os
from pathlib import Path
import typing
import math
from collections import namedtuple
from itertools import compress

Square = namedtuple("Square", ["x", "y", "side_x", "side_y"])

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
    if square.side_y == 0 and square.side_x == 0:
        return False
    
    if square.x + square.side_x >= max_x:
        return False
    if square.x - square.side_y < 0:
        return False
    
    if square.y + square.side_y + square.side_x >= max_y:
        return False
    
    return (
        mapa[square.x][square.y]
        and mapa[square.x + square.side_x][square.y + square.side_y]
        and mapa[square.x - square.side_y][square.y + square.side_x]
        and mapa[square.x + square.side_x - square.side_y][square.y + square.side_y + square.side_x]
    )

def find_squares(mapa: list[list[bool]]):
    max_y = len(mapa)
    max_x = len(mapa[0]) if max_y > 0 else 0
    squares = set()
    
    for i in range(max_x):
        for j in range(max_y):
            max_side_x = max_x - i
            max_side_y = max_y - j
            sqs = [
                Square(i,j,side_x,side_y) 
                for side_x in range(0,max_side_x) 
                for side_y in range(1,max_side_y - side_x) # -side_x optimalizace protoze 2 bod je  y + side_x + side_y
                ]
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