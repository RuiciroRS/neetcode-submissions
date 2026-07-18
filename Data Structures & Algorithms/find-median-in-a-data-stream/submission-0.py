class MedianFinder:

    def __init__(self):
        # large is a minheap; small is a maxheap of its values we do it in negatives
        # as it is not native to python
        # this to get the "bigger" value of the first half
        self.small, self.large = [], []

    def addNum(self, num: int) -> None:
        # O(logn) all remove and add operations
        heapq.heappush(self.small, -1* num)

        # make sure every num in small is smaller than large
        if self.small and self.large and (-1* self.small[0] > self.large[0]):
            val = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        
        # check uneven size
        if len(self.small) > len(self.large) + 1:
            val = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, val)

        if len(self.large) > len(self.small) + 1:
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -1 * val)


    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -1 * self.small[0]
        
        if len(self.large) > len(self.small):
            return self.large[0]
        
        return (-1* self.small[0] + self.large[0])/2
        