import os
from pathlib import Path
import typing
import math

os.chdir(Path(__file__).parent)

def parse_input(data: typing.List[str]):
    counts = {}
    for row in data:
        row = row.strip()
        if len(row) == 0:
            continue
        row = int(row)
        if row not in counts:
            counts[row] = 0
        counts[row] += 1 
    return counts


def main() -> None:

    with open("input.txt", "r") as fs:
        data = fs.readlines()

    counts = parse_input(data)
    s = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    N = 3
    print("Top 3: ", s[:N])


    print("Result:", math.prod([x[0] for x in s[:N]]))



if __name__ == "__main__":
    main()