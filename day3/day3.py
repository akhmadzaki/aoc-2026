from collections import defaultdict
import sys

if len(sys.argv) < 3:
    sys.exit("Usage: python3 day3.py <input_file> <part>\n\nExample: python3 day3.py example-input 1")

def part1():
    with open(sys.argv[1], "r") as f:
        grid = f.readlines()
        for i in range(len(grid)):
            grid[i] = list(grid[i].replace('\n', ''))
        
        rows = len(grid)
        cols = len(grid[0])
        ans = 0
        for i in range(1, rows):
            for j in range(i, rows):
                for k in range(i, cols):
                    # print((j-i,k-i), (j, k-i), (j-i, k), (j,k))
                    if grid[j-i][k-i] == "#" and grid[j][k-i] == "#" and grid[j-i][k] == "#" and grid[j][k] == "#":
                        ans += 1
        
        print("Answer:", ans)

def part2():
    with open(sys.argv[1], "r") as f:
        pass

if sys.argv[2] == "1":
    part1()
elif sys.argv[2] == "2":
    part2()


        

    