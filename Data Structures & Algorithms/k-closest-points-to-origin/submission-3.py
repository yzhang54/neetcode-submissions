class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        heap = []
        for point in points:
            x,y = point
            dis = x**2 + y**2
            heapq.heappush(heap, [-dis,x,y])

            # print("start")
            # print(heap)
            # print("---")
            while len(heap) > k:
                heapq.heappop(heap)
            # print(heap)

        print(heap)
        res = []
        for i in range(len(heap)):
            _, x, y = heapq.heappop(heap)
            res.append([x,y])
        
        return res