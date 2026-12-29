class Solution:  # @4 封装本题解法。
    def read(self,buf,n):  # @5
        tmp = [""]*4  # @6
        written = 0  # @7
        while written<n:  # @8
            got = self.read4(tmp)  # @9
            take = min(got,n-written)  # @10
            for i in range(take):  # @11
                buf[written+i] = tmp[i]  # @12
            written += take  # @14
            if got<4:  # @15
                break  # @16
        return written  # @19
    source = ""  # @21
    offset = 0  # @22
    def read4(self,tmp):  # @23
        k = 0  # @24
        while k<4 and self.offset<len(self.source):  # @25
            tmp[k] = self.source[self.offset]  # @26
            k += 1  # @27
            self.offset += 1  # @28
        return k  # @30
# %%
def solve(data,s):
    s.source=data.line()
    data.check(len(s.source)<=60 and all("a"<=x<="z" or "A"<=x<="Z" or "0"<=x<="9" for x in s.source),"文件至多 60 个英文字母或数字。")
    n=data.range(data.num(),0,64)
    buf=[""]*n
    k=s.read(buf,n)
    data.check(0<=k<=n,"读入数量无效。")
    return str(k)+"#"+"".join(buf[:k])
