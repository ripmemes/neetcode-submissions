class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        out = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            if stack :
                peek_idx = stack[-1]
                while stack and temperatures[i] > temperatures[peek_idx] :
                    out[peek_idx] = i - peek_idx
                    stack.pop()
                    peek_idx = stack[-1] if stack else i
            stack.append(i)
        return out


        