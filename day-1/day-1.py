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
    result = int(amounts[0])*int(amounts[1])*int(amounts[2])
    print("Part 1:", result)

def solve_part_2(data):
    amounts = {}
    for num in data:
        amounts[num] = amounts.get(num, 0) + 1
    amounts = sorted(amounts, key=lambda num: amounts[num], reverse=False)
    result = int(amounts[0])*int(amounts[1])*int(amounts[2])
    print("Part 2:", result)

solve_part_1(content)
solve_part_2(content)