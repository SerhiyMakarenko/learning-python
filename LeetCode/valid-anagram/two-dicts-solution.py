class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_counts = {}
        t_counts = {}
        for w in s:
            s_counts[w] = s_counts.get(w, 0) + 1
        
        for i in t:
            t_counts[i] = t_counts.get(i, 0) + 1
        
        if s_counts == t_counts:
            return True
        else:
            return False
