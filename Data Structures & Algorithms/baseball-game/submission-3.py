class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # keep a stack with a pointer at the last index
        # iterate through operations 
        stack = []
        total = 0
        for op in operations:
            if op == "+":
                total += stack[-2] + stack[-1]
                stack.append(stack[-2] + stack[-1])
            elif op == "D":
                total += (stack[-1] * 2)
                stack.append(stack[-1] * 2)
            elif op == "C":
                total -= stack.pop()
            else:
                total += int(op)
                stack.append(int(op))
        return total