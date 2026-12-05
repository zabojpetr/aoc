import os
from pathlib import Path
import numpy as np
from collections import namedtuple

Tree = namedtuple("Tree", ["width", "length", "presents"])

os.chdir(Path(__file__).parent)

def parse_input(data: list[str]) -> tuple[list[np.array], list[Tree]]:
    presents = []
    trees = []

    in_present = False
    in_tree = False
    present = []

    for row in data:
        row = row.strip()

        if len(row) == 0:
            if in_present:
                presents.append(np.array(present))
                present = []

            in_present = False
            in_tree = False
            continue

        if not(in_present or in_tree):
            parts = row.split(":")

            try:
                int(parts[0])
                in_present = True
                continue
            except Exception as e:
                in_tree = True

        if in_present:
            present_part = [1 if c == "#" else 0 for c in row]
            present.append(present_part)

        if in_tree:
            parts = row.split(":")
            width, length = list(map(int, parts[0].split("x")))
            presents_counts = list(map(int, parts[1].strip().split(" ")))

            trees.append(Tree(width, length, presents_counts))
            

    return presents, trees

def easy_fit(tree: Tree, presents: list[np.array]):
    num_presents = sum(tree.presents)
    free_spaces = (tree.width // 3) * (tree.length // 3)

    return num_presents <= free_spaces

def easy_cannot_fit(tree: Tree, presents: list[np.array]):
    filled_space = sum([num * present.sum() for num, present in zip(tree.presents, presents)])
    free_spaces = tree.width * tree.length

    return filled_space > free_spaces


def compute(trees: list[Tree], presents: list[np.array]):
    can_fit = 0
    cannot_fit = 0
    dont_know = 0

    for tree in trees:
        if (easy_fit(tree, presents)):
            can_fit += 1
        elif (easy_cannot_fit(tree, presents)):
            cannot_fit += 1
        else:
            dont_know += 1

    print(can_fit, cannot_fit, dont_know)


def main() -> None:
    with open("input.txt", "r") as fs:
        data = fs.readlines()

    presents, trees = parse_input(data)
    d = compute(trees, presents)
        
    print("Fits:", d)

if __name__ == "__main__":
    main()