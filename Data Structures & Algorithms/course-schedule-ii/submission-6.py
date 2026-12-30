class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        premap = {i : [] for i in range(numCourses)}

        for c, p in prerequisites:
            premap[c].append(p)

        cycle = set()
        visited = []

        def dfs(course):
            if course in cycle:
                return False

            if course in visited:
                return True

            if premap[course] == []:
                visited.append(course)
                return True

            cycle.add(course)
            for pre in premap[course]:
                if not dfs(pre):
                    return False
            premap[course] = []
            visited.append(course)
            cycle.remove(course)
            return True

        for i in range(numCourses):
            if not dfs(i):
                return []

        return visited
        