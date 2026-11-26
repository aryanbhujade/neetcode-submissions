class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        temp = {}
        for i in nums:
            temp[i] = temp.get(i, 0) + 1

        heap = []
        for i, freq in temp.items():
            heapq.heappush(heap, (freq,i))
            if len(heap) > k:
                heapq.heappop(heap)

        return [i for freq, i in heap]