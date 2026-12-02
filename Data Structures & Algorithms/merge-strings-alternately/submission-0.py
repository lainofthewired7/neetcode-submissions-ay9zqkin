class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        final = ""

        i = 0

        while i < len(word1) and i < len(word2):

            final += word1[i]

            final += word2[i]

            i+=1

        if i < len(word1):

            final += word1[i:]

        if i < len(word2):

            final += word2[i:]

        return final