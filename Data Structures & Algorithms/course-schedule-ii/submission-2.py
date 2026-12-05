from collections import defaultdict, deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        dependants: dict[int, set[int]] = defaultdict(set)
        depends_on_counts: dict[int, int] = defaultdict(int)

        for course, preq in prerequisites: 
            depends_on_counts[course] += 1
            dependants[preq].add(course)

        ordering = []
        ready = deque()

        for i in range(numCourses):
            if i not in depends_on_counts:
                ready.append(i)
        
        while ready:
            course = ready.popleft()
            if depends_on_counts[course] == 0:  # this course doesn't depend on any other
                ordering.append(course)
                for dependant in dependants[course]:
                    depends_on_counts[dependant] -= 1
                    if depends_on_counts[dependant] == 0: ## we could even skip this check
                        ready.append(dependant)
            
        return ordering if len(ordering) == numCourses else []



