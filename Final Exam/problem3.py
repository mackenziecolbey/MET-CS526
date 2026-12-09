##final exam
##problem 3 - paving the park trails

import sys

class UnionFind:
    def __init__(self, sites):
        self.parent = {}
        self.size = {}

        for site in sites:
            self.parent[site] = site
            self.size[site] = 1

    def find(self, site):
        if self.parent[site] != site:
            self.parent[site] = self.find(self.parent[site])

        return self.parent[site]

    def union(self, site1, site2):
        root1 = self.find(site1)
        root2 = self.find(site2)

        if root1 == root2:
            return False

        if self.size[root1] < self.size[root2]:
            root1, root2 = root2, root1

        self.parent[root2] = root1
        self.size[root1] += self.size[root2]

        return True

def kruskal(sites, trails):
    groups = UnionFind(sites)
    selected = []
    total_cost = 0

    trails.sort(key=lambda trail: trail[0])

    for cost, site1, site2, original in trails:
        if len(selected) == len(sites) - 1:
            break

        if groups.union(site1, site2):
            selected.append(original)
            total_cost += cost

    if len(selected) != len(sites) - 1:
        print("Cannot connect all sites")
        return
    print("Trails to pave:")

    for trail in selected:
        print(trail)

    print(f"Total cost: {total_cost}")

def main():
    sites = sys.stdin.readline().split()
    trails = []

    for line in sys.stdin:
        original = line.rstrip("\r\n")

        if original.strip():
            site1, site2, cost = original.split()
            trails.append((int(cost), site1, site2, original))

    kruskal(sites, trails)

if __name__ == "__main__":
    main()


