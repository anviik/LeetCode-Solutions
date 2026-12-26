class Solution:
    def calculateTime(self, keyboard: str, word: str) -> int:
        ab = {v: k for k, v in enumerate(keyboard)}
        word = keyboard[0] + word
        total = 0
        for i in range(len(word)-1):
            total += abs(ab[word[i]] - ab[word[i+1]])
            print (ab[word[i]], ab[word[i-1]])
        return total