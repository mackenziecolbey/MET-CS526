##final exam
##problem 2 - save the village from flooding

import sys
import heapq

def prevent_flood(cracks, threshold, drain):
    heap = []
    time = 0
    water = 0
    max_water = 0
    total_size = 0
    i = 0
    n = len(cracks)

    while i < n or heap:

        if not heap and i < n and time < cracks[i][0]:
            gap = cracks[i][0] - time
            water = max(0, water - drain * gap)
            time = cracks[i][0]

        while i < n and cracks[i][0] == time:
            arrival, size = cracks[i]
            heapq.heappush(heap, -(size - arrival))
            total_size += size
            i += 1

        if heap:
            largest = -heapq.heappop(heap) + time
            total_size -= largest

        water = max(0, water + total_size - drain)
        max_water = max(max_water, water)

        if water >= threshold:
            print("FLOOD")
            print(time)
            print(water)
            return

        total_size += len(heap)
        time += 1

    print("SAFE")
    print(max_water)

def main():
    n = int(sys.stdin.buffer.readline())
    threshold = int(sys.stdin.buffer.readline())
    drain = int(sys.stdin.buffer.readline())

    cracks = []

    for _ in range(n):
        arrival, size = map(int, sys.stdin.buffer.readline(). split())
        cracks.append((arrival, size))

    prevent_flood(cracks, threshold, drain)

if __name__ == "__main__":
    main()

