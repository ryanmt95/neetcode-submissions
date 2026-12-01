class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        anagramMap = dict()
        s1Count = [0] * 26
        s2Count = [0] * 26

        for c in s1:
            charIndex = ord(c) - ord('a')
            s1Count[charIndex] += 1

        for c in s2[:len(s1)]:
            charIndex = ord(c) - ord('a')
            s2Count[charIndex] += 1

        anagramMap[tuple(s1Count)] = True
        if tuple(s2Count) in anagramMap:
            return True

        for right in range(len(s1), len(s2)):
            left = right - len(s1)
            s2Count[ord(s2[right]) - ord('a')] += 1
            s2Count[ord(s2[left]) - ord('a')] -= 1

            if tuple(s2Count) in anagramMap:
                return True

        return False


