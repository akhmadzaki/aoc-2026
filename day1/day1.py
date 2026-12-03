from collections import defaultdict
import heapq
import sys
import os

if len(sys.argv) < 3:
    sys.exit("Usage: python3 day1.py <input_file> <part>\nExample: python day1.py example-input 1")

def part1():
    with open(sys.argv[1], "r") as f:
        freq = defaultdict(int)

        ids = f.readlines()
        ids = [int(id.replace('\n', '')) for id in ids ]
        
        for id in ids:
            freq[id] += 1
        
        max_heap = []
        for key, value in freq.items():
            heapq.heappush(max_heap, (-value, key))
        
        ans = 1
        for _ in range(3):
            _, id = heapq.heappop(max_heap)
            ans *= id
        
        print("Answer:", ans)


def part2():
    with open(sys.argv[1], "r") as f:
        freq = defaultdict(int)

        ids = f.readlines()
        ids = [int(id.replace('\n', '')) for id in ids ]
        
        for id in ids:
            freq[id] += 1
        
        min_heap = []
        for key, value in freq.items():
            heapq.heappush(min_heap, (value, key))
        
        ans = 1
        for _ in range(3):
            _, id = heapq.heappop(min_heap)
            ans *= id
        
        print("Answer:", ans)

if sys.argv[2] == "1":
    part1()
elif sys.argv[2] == "2":
    part2()


        

    