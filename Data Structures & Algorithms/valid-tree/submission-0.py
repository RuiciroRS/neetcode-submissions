class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        tree_path = {i : [] for i in range(n)}

        for s, f in edges:
            tree_path[s].append(f)
            tree_path[f].append(s)

        visit = set()
        def dfs(i, prev):
            if i in visit:
                return False
            
            visit.add(i)
            for elem in tree_path[i]:
                if elem == prev:
                    continue
                if not dfs(elem, i):
                    return False
            
            return True
        
        return dfs(0, -1) and n == len(visit)