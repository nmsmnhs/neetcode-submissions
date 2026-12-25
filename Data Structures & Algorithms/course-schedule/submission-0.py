class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereqs = {i : [] for i in range(numCourses)}
        for a, b in prerequisites:
            prereqs[a].append(b)

        visited = set()

        def dfs(course):
            if course in visited:
                return False
            if prereqs[course] == []:
                return True
            
            visited.add(course)
            for c in prereqs[course]:
                if not dfs(c):
                    return False
            
            visited.remove(course)
            prereqs[course] = []
            return True

        for i in range(numCourses):
            if not dfs(i):
                return False

        return True