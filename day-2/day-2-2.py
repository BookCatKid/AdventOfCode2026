from pathlib import Path
from unittest import result

script_dir = Path(__file__).resolve().parent
file_path = script_dir / "data.txt"

with open(file_path, "r", encoding="utf-8") as f:
    program = list(f.read())

color_series = list("roygbv"*len(program))
position = 0
distance = 0

final_list = ""
total_distance = 0

print("checkpoint")
print(program)
print(color_series)

def get_distance(color, position, color_series):
    return color_series[(position+1)::].index(color)+1

def get_best_distance(program, position, color_series):
    best_color = ""
    current_amount = 0
    for color in program:
        # print(color, "distance", get_distance(color, position, color_series))
        # print(current_amount)
        if get_distance(color, position, color_series) > current_amount:
            best_color = color
            current_amount = get_distance(color, position, color_series)
    return best_color, current_amount

for i in range(len(program)):
    result_1 = get_best_distance(program, position, color_series)
    program.remove(result_1[0])
    color_series = color_series[result_1[1]::]
    final_list += result_1[0]
    total_distance += result_1[1]
    # print(result_1)
    # print(program)
    # print(color_series)

print(final_list)
print(total_distance)