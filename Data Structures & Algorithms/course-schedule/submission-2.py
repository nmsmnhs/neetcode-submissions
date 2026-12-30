class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        premap = {i : [] for i in range(numCourses)}

        for c, p in prerequisites:
            premap[c].append(p)

        visited = set()

        def dfs(course):
            if course in visited:
                return False
            if premap[course] == []:
                return True

            visited.add(course)
            for pre in premap[course]:
                if not dfs(pre):
                    return False
            premap[course] = []
            visited.remove(course)
            return True

        for i in range(numCourses):
            if not dfs(i):
                return False

        return True