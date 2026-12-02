class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        stack = []

        n = len(temperatures)

        ret = [0] * n

        for i in range (n):

            while stack and temperatures[stack[-1]] < temperatures[i]:

                entry = stack.pop()

                ret[entry] = i-entry

            stack.append(i)

        return ret

            

        



            

            

            

            




        