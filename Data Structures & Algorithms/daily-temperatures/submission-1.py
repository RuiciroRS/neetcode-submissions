class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        """
        largest = float("-inf")
        queue = []
        res = []
        for i in range(len(temperatures)-1 , -1, -1):
            curr = temperatures[i]
            if curr >= largest:
                largest = curr
                res.insert(0, 0)
                queue = [curr]
            else:
                till_bigger = 0
                while till_bigger < len(queue):
                    if queue[till_bigger] > curr:
                        res.insert(0, till_bigger + 1)
                        break
                    till_bigger += 1
                queue.insert(0, curr)

        return res
        """

        res = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            curr_temp = temperatures[i]
            while stack and curr_temp > stack[-1][0]:
                stack_temp, stack_ind = stack.pop()
                res[stack_ind] = i - stack_ind
            stack.append((curr_temp, i))
        return res

        