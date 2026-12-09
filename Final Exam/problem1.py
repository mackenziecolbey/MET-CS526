##final exam
##problem 1 - the longest ski run

import sys

def longest_ski_run(mountain, m, n):
    cells = []

    for row in range(m):
        for col in range(n):
            cells.append((mountain[row][col], row, col))


    cells.sort()

    dp = [[0] * n for _ in range(m)]
    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1), (0, 1),
        (1, -1), (1, 0), (1, 1)
    ]

    longest = 0

    for altitude, row, col in cells:
        for dr, dc in directions:
            new_row = row + dr
            new_col = col + dc

            if 0 <= new_row < m and 0 <= new_col < n:

                if mountain[new_row][new_col] < altitude:
                    dp[row][col] = max(
                        dp[row][col],
                        1 + dp[new_row][new_col]
                    )

        longest = max(longest, dp[row][col])

    return longest

def main():
    m = int(sys.stdin.readline())
    n = int(sys.stdin.readline())

    mountain = []

    for _ in range(m):
        row = list(map(int, sys.stdin.readline().split()))
        mountain.append(row)

    print(longest_ski_run(mountain, m, n))

if __name__ == "__main__":
    main()