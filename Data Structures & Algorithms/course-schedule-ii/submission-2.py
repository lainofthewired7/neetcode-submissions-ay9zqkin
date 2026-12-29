class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        adj = defaultdict(list)
        in_degree = [0] * numCourses
        count = 0

        for course, prereq in prerequisites:
            adj[prereq].append(course)
            in_degree[course] += 1

        q = deque()
        ret = []

        for i in range (len(in_degree)):
            if in_degree[i] == 0:
                q.append(i)
        
        while q:
            cur = q.popleft()
            ret.append(cur)
            count+=1
            if cur in adj:
                for neigh in adj[cur]:
                    in_degree[neigh] -= 1
                    if in_degree[neigh] == 0:
                        q.append(neigh)

        if count == numCourses:
            return ret
        else:
            return []
        

        

        
    
