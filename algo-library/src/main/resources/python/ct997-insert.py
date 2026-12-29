class Solution:  # @4 封装本题解法。
    def generatePalindromes(self,s):  # @5
        out = []  # @6
        freq = [0]*26  # @7
        for c in s:  # @8
            i = ord(c)-ord("a")  # @9
            freq[i] += 1  # @10
        middle = ""  # @12
        for i in range(26):  # @13
            if freq[i]%2==1:  # @14
                if middle:  # @15
                    return out  # @16
                middle = chr(ord("a")+i)  # @18
            freq[i] //= 2  # @20
        parts = set()  # @22
        parts.add("")  # @23
        for i in range(26):  # @24
            c = chr(ord("a")+i)  # @25
            for k in range(freq[i]):  # @26
                nxt = set()  # @27
                for word in sorted(parts):  # @28
                    for pos in range(len(word)+1):  # @29
                        x = word[:pos]+c+word[pos:]  # @30
                        nxt.add(x)  # @31
                parts = nxt  # @34
        for left in sorted(parts):  # @37
            out.append(left+middle+left[::-1])  # @38
        return out  # @40
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=8 and all("a"<=v<="z" for v in a),"请输入长度为 1 至 8 的小写字母串。")
    return s.generatePalindromes(a)
