from pathlib import Path

script_dir = Path(__file__).resolve().parent
file_path = script_dir / "data.txt"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read().split("\n")


def solve_part_1(data):
    amounts = {}
    for num in data:
        amounts[num] = amounts.get(num, 0) + 1
    amounts = sorted(amounts, key=lambda num: amounts[num], reverse=True)
    result = int(amounts[0]) * int(amounts[1]) * int(amounts[2])
    return result


def solve_part_2(data):
    amounts = {}
    for num in data:
        amounts[num] = amounts.get(num, 0) + 1
    amounts = sorted(amounts, key=lambda num: amounts[num], reverse=False)
    result = int(amounts[0]) * int(amounts[1]) * int(amounts[2])
    return result


if __name__ == "__main__":
    print("Part 1:", solve_part_1(content))
    print("Part 2:", solve_part_2(content))
