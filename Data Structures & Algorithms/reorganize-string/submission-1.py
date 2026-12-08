import heapq
from collections import deque
class Solution:
    def reorganizeString(self, s: str) -> str:
        # 这道题我想的是
        # 先把 s frequency count, and then put them into a max heap [freq, letter], we pop each time , and comapre it the char has appeared before. and then we put it into queue, queue store elements that are not ready yet. when the front of queue has not appeared in the output before, we put it back to the heap 

        counter = Counter(s)

        heap = []
        for char, freq in counter.items():
            heapq.heappush(heap, [-freq, char])

        res = ""
        prev = None 

        while heap:
            print("heap", heap)
            print("res", res)
            print("prev", prev)

            freq, char = heapq.heappop(heap)
            res += char

            # we find a new prev, add the old prev back
            if prev:
                if prev[0] != 0:
                    heapq.heappush(heap, prev)
            
            prev = [freq+1, char]
            


        # print(res)
        # return res
        return res if len(res) == len(s) else ""

