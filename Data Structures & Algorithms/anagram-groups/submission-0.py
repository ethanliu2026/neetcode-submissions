class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = dict()
        for i in range(len(strs)):
            s = ''.join(sorted(strs[i]))
            d[s] = d.get(s, []) + [strs[i]]
        res = []
        for n in d:
            res.append(d[n])
        return res
