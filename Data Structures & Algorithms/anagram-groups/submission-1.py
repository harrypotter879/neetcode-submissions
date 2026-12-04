class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        key_v = dict()

        for i in strs:
            key = "".join(sorted(i))

            if key not in key_v:
                key_v[key] = []

            key_v[key].append(i)

        end = list(key_v.values())
        return end