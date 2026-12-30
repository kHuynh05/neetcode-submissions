class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        #calculate how long it takes to get to the target with position and speed
        #for loop to go through each position

        pair = [(p,s) for p, s in zip(position, speed)]
        pair.sort(reverse=True)
        stack = []

        for p,s in pair:
            stack.append((target - p) / s)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)
