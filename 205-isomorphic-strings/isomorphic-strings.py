class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:

        f1 = {}
        f2 = {}

        n = len(s)
        n2 = len(t)
        if n != n2:
            return False

        for i in range(n):
            
            f1[s[i]] = f1.get(s[i],[]) + [i]

            f2[t[i]] = f2.get(t[i],[]) + [i]

            if f1[s[i]] != f2[t[i]]:
                return False
            
        return True

        
        