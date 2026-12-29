class Solution:  # @4 封装本题解法。
    def read(self,buf,n):  # @5
        tmp = [""]*4  # @6
        written = 0  # @7
        pos = 0  # @8
        limit = 0  # @9
        while written<n:  # @10
            if pos==limit:  # @11
                limit = self.read4(tmp)  # @12
                pos = 0  # @13
                if limit==0:  # @14
                    break  # @15
            buf[written] = tmp[pos]  # @18
            pos += 1  # @19
            written += 1  # @20
        return written  # @22
    source = ""  # @24
    offset = 0  # @25
    def read4(self,tmp):  # @26
        k = 0  # @27
        while k<4 and self.offset<len(self.source):  # @28
            tmp[k] = self.source[self.offset]  # @29
            k += 1  # @30
            self.offset += 1  # @31
        return k  # @33
# %%
def solve(data,s):
    s.source=data.line()
    data.check(len(s.source)<=60 and all("a"<=x<="z" or "A"<=x<="Z" or "0"<=x<="9" for x in s.source),"文件至多 60 个英文字母或数字。")
    n=data.range(data.num(),0,64)
    buf=[""]*n
    k=s.read(buf,n)
    data.check(0<=k<=n,"读入数量无效。")
    return str(k)+"#"+"".join(buf[:k])
