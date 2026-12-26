class Solution:
    def isPalindrome(self, s: str) -> bool:
        nocase = s.lower()
        nocase = nocase.replace(" ","") 

        listt = []
        for c in nocase: #never modify the list when iterating that list! a big blunder
            if c.isalnum():
                listt.append(c)

        final = "".join(listt)
        finalrev = "".join(reversed(listt))

        return final==finalrev