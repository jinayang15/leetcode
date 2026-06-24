from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        if len(prerequisites) == 0: return True
        neighbors = defaultdict(list)

        for requirement in prerequisites:
            neighbors[requirement[0]].append(requirement[1])
        print(neighbors)

        visited = set()
        to_visit = [prerequisites[0][0]]
        while len(to_visit) > 0:
            current = to_visit.pop()
            print(current)
            if current in visited:
                return False
            visited.add(current)
            to_visit.extend(neighbors[current])
        return True
    
    # incomplete solution, does not visit 
        
