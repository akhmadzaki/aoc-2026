from collections import defaultdict
import sys

if len(sys.argv) < 3:
    sys.exit("Usage: python3 day2.py <input_file> <part>\n\nExample: python3 day2.py example-input 1")

def part1():
    waypoint = {"r": 0, "o": 1, "y": 2, "g": 3, "b":4, "v": 5}
    prev = "r"
    steps = 0
    with open(sys.argv[1], "r") as f:
        commands = f.readline()

        for c in commands:
            if waypoint[c] == waypoint[prev]:
                steps += 6
            elif waypoint[c] > waypoint[prev]:
                steps += (waypoint[c] - waypoint[prev])
            elif waypoint[c] < waypoint[prev]:
                steps += (6 - waypoint[prev] - 1) + (waypoint[c] + 1)
            
            prev = c
        
        print("Answer:", steps)


def part2():
    waypoint = {"r": 0, "o": 1, "y": 2, "g": 3, "b":4, "v": 5}
    prev = "r"
    steps = 0

    #find all r, then v -> b -> g -> y -> o "rvbgyo"
    
    with open(sys.argv[1], "r") as f:
        commands = f.readline()

        freq = defaultdict(int)

        for c in commands:
            freq[c] += 1
        
        optimized_order = "rvbgyo"
        rearranged_commands = ""

        for c in optimized_order:
            if c in freq:
                rearranged_commands += freq[c] * c

        for c in rearranged_commands:
            if waypoint[c] == waypoint[prev]:
                steps += 6
            elif waypoint[c] > waypoint[prev]:
                steps += (waypoint[c] - waypoint[prev])
            elif waypoint[c] < waypoint[prev]:
                steps += (6 - waypoint[prev] - 1) + (waypoint[c] + 1)
            
            prev = c
        
        print("Answer:", steps)

if sys.argv[2] == "1":
    part1()
elif sys.argv[2] == "2":
    part2()


        

    