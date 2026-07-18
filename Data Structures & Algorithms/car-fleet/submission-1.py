class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        """
        First we sort in descending order by position

        Example 2 [4, 1, 0, 7] | [2, 2, 1, 1]

        goes to:
        [(7, 1), (4, 2), (1, 2), (0, 1)]

        We then append to the stack in how much time it will reach the target

        something like [10-7/1 = 3; 10-4/2 = 3; 10-1/2 = 4.5; 10/1 = 10]

        and only when we have 2 or more elements inserted, we check if the last inserted arrives in less time
        as it would "stagger" behind the slowest car, hence we only keep the second to last pos
        thats why it is a simple pop of the faster car. 
        """
        sorted_pairs = [(p,s) for p, s in zip(position, speed)]
        sorted_pairs.sort(reverse=True)
        stack = []
        for p, s in sorted_pairs:
            stack.append((target - p)/s)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        
        return len(stack)

