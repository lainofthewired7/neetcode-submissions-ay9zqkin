class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        seen = set()
        ret = 0
        adj = defaultdict(list)

        for src, dst in edges:
            adj[src].append(dst)
            adj[dst].append(src)

        for i in range (n):
            if i not in adj:
                adj[i] = []


        def dfs(node):
            if node in seen:
                return
            seen.add(node)
            for nei in adj[node]:
                dfs(nei)

    
        for node in adj:
            if node in seen:
                continue
            else:
                ret+=1
                dfs(node)
        
        return ret


    


