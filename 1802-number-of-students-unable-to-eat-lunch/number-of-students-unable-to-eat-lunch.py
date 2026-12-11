from collections import deque
class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        q = deque(students)
        i = 0
        failattempts = 0
        while q and failattempts < len(q) :
            if sandwiches[i] == q[0] :
                i += 1
                q.popleft()
                failattempts = 0
            else :
                first_element = q.popleft()
                q.append(first_element)
                failattempts += 1
        return len(q)