from collections import deque
class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        time = 0
        q = deque(range(len(tickets)))
        while q :
            person = q.popleft()
            tickets[person] -= 1
            time += 1
            if person == k and tickets[person] == 0 :
                return time
            if tickets[person] > 0 :
                q.append(person)

        '''val = q[k]
        pos = k
        while val != 0 :
            if pos == 0 :
                time += 1
                val -= 1
                popreq = q.popleft()
                if val == 0:
                    break
                else :'''
