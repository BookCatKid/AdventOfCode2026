from pathlib import Path

script_dir = Path(__file__).resolve().parent
file_path = script_dir / "data.txt"

with open(file_path, "r", encoding="utf-8") as f:
    program = list(f.read())

test = list("roygbv"*len(program))
position = 0
distance = 0


print("checkpoint")
# print(program)
# print(test)

for color in program:
    # print("looking for", color)
    position = test.index(color)
    distance += (position+1)
    # print(test)
    # print("added distance", (position+1))
    test = test[(position+1)::]
    # print("---")

print(distance-1)