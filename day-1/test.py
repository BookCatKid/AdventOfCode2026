from solve import solve_part_1, solve_part_2
from pathlib import Path

script_dir = Path(__file__).resolve().parent
test_data_path = script_dir / "test_data.txt"
test_results_path = script_dir / "test_results.txt"

with open(test_data_path) as f:
    test_data = f.read().split("\n")

with open(test_results_path) as f:
    test_results = f.read().split("\n")

if int(solve_part_1(test_data)) == int(test_results[0]):
    print("Part 1 test data sovled correctly")

if int(solve_part_2(test_data)) == int(test_results[1]):
    print("Part 2 test data sovled correctly")
