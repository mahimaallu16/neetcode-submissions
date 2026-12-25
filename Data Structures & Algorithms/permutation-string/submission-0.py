class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        count1 = {}
        count2 = {}

        for i in s1:
            count1[i] = count1.get(i, 0) + 1

        k = len(s1)

        for i in range(k):
            count2[s2[i]] = count2.get(s2[i], 0) + 1

        if count1 == count2:
            return True

        for i in range(k, len(s2)):
            new_char = s2[i]
            old_char = s2[i-k]

            count2[new_char] = count2.get(new_char, 0) + 1

            count2[old_char] -= 1

            if count2[old_char] == 0:
                del count2[old_char]

            if count1 == count2:
                return True

        return False