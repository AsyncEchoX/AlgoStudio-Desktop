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
        half = [""]*(len(s)//2)  # @22
        size = self.visit(freq,half,0,middle,out)  # @23
        return out  # @24
    def visit(self,freq,half,p,middle,out):  # @26
        if p==len(half):  # @27
            left = "".join(half)  # @28
            out.append(left+middle+left[::-1])  # @29
            return len(out)  # @30
        for i in range(26):  # @32
            if freq[i]>0:  # @33
                freq[i] -= 1  # @34
                half[p] = chr(ord("a")+i)  # @35
                self.visit(freq,half,p+1,middle,out)  # @36
                freq[i] += 1  # @37
        return len(out)  # @40
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=8 and all("a"<=v<="z" for v in a),"请输入长度为 1 至 8 的小写字母串。")
    return s.generatePalindromes(a)
