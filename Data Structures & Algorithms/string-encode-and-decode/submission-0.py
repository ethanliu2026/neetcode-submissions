class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''
        for s in strs:
            order = [str(ord(v)) for v in s]
            res += ','.join(order) + ',;,'
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        L = ['']
        count = 0
        word = s.split(',')
        print(word)
        for c in word:
            if c.isdigit():
                L[count] += chr(int(c))
            elif c == ';':
                count += 1
                L.append('')
        return L[:-1]