from collections import Counter
import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        heap = [-cnt for cnt in count.values()]
        heapq.heapify(heap)

        queue = []
        time = 0

        while heap or queue:
            time += 1

            if not heap:
                time = queue[0][1]
            else:
                cnt_left = heapq.heappop(heap) + 1
                if cnt_left:
                    queue.append((cnt_left, time + n))
                    
            if queue and queue[0][1] == time:
                heapq.heappush(heap, queue.pop(0)[0])

        return time