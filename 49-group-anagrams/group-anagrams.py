class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans={}
        for w in strs:
            key = "".join(sorted(w))
            print(key)
            if key not in ans :
                ans[key] = []
            ans[key].append(w)
        return(list(ans.values()))

