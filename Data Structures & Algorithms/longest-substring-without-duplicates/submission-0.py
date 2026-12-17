class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = []
        st = []
        best = 0
        for i in range(len(s)):
            if s[i] not in l:
                l.append(s[i])
            else:
                l.append(s[i])
                j = 0
                while l[j] != s[i]:
                    l.remove(l[j])
                l.remove(l[j])
            best = max(best,len(l))
        return best
                
        
