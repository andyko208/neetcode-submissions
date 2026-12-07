class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # keep a stack with a pointer at the last index
        # iterate through operations 
        stack = []
        total = 0
        for op in operations:
            if op == "+":
                if len(stack) > 1:
                    stack.append(stack[-2] + stack[-1])
                    total += stack[-2] * stack[-1]
            elif op == "D":
                if stack:
                    stack.append(stack[-1] * 2)
                    total += stack[-1] * 2
            elif op == "C":
                if stack:
                    total -= stack[-1]
                    stack.pop()
            else:
                stack.append(int(op))
                total += stack[-1]
        return sum(stack)