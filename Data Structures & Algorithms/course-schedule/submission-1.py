class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        courses = {i: [] for i in range(numCourses)}

        for a, b in prerequisites:
            courses[a].append(b)
        
        visiting = set()

        def dfs(crs):
            if crs in visiting:
                return False
            if courses[crs] == []:
                return True

            visiting.add(crs)
            for req in courses[crs]:
                if not dfs(req):
                    return False
            visiting.remove(crs)
            courses[crs] = []
            return True

        
        for c in range(numCourses):
            if not dfs(c):
                return False
        
        return True