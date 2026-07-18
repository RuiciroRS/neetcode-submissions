class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # sbs
        """
        1. Count frequency of every num
        2. Store elements by frequency, note that max freq is len(nums)
        3. Iterate in reverse order by k appending to a res array
        4. Return res 
        """
        freq_count = {}


        for num in nums:
            freq_count[num] = 1 + freq_count.get(num, 0)

        freq_arr = [[] for i in range(len(nums) + 1)]

        for n, c in freq_count.items():
            freq_arr[c].append(n)
        
        res = []
        for i in range(len(freq_arr) -1, 0, -1):
            for elem in freq_arr[i]:
                res.append(elem)
                if len(res) == k:
                    return res
