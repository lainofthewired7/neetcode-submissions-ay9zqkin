class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        uf = UnionFind(n)
        count = n

        for n1, n2 in edges:
            if uf.union(n1, n2):
                count -= 1

        print("parent: ", uf.parent, " rank: ", uf.rank)

        return count
            
class UnionFind:
    def __init__(self, n) -> None:
        self.parent = [i for i in range (n)]
        self.rank = [1 for i in range (n)]

    def find(self, node) -> int:
        res = node
        while res != self.parent[res]:
            self.parent[res] = self.parent[self.parent[res]]
            res = self.parent[res]
        return res

    def union(self, node1, node2) -> bool:

        p1, p2 = self.find(node1), self.find(node2)
        
        if p1 == p2:
            return 0

        if self.rank[p1] > self.rank[p2]:
            self.parent[p2] = p1
            self.rank[p1] += self.rank[p2]
        else:
            self.parent[p1] = p2
            self.rank[p2] += self.rank[p1]
        
        return 1
            
    

    