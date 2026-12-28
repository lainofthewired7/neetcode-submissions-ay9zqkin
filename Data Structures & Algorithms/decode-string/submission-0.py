class Solution:
    def decodeString(self, s: str) -> str:
        
        cur, stack, k = "", [], 0

        for char in s:

            if char.isdigit():
                k = (k * 10) + int(char)
            
            elif char.isalpha():
                cur += char

            elif char == "[":
                stack.append((cur, k))
                cur, k = "", 0

            else:
                prev, count = stack.pop()
                cur = prev + (cur * count)

        return cur