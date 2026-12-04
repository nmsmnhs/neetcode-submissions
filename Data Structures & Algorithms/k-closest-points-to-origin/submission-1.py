import heapq, math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for coor in points:
            dist = math.sqrt((coor[0])**2 + (coor[1])**2)
            if len(heap) >= k:
                heapq.heappush(heap, (-dist, coor))
                heapq.heappop(heap)
            else:
                heapq.heappush(heap, (-dist, coor))

        return [i[1] for i in heap] if heap else []