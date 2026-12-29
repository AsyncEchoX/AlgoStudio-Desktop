class Solution:  # @4 封装解法，每次处理一组独立输入。
    def ipToCIDR(self, start: int, n: int) -> list[str]:  # @5
        out = []  # @6
        while n > 0:  # @7
            size = 1  # @8
            prefix = 32  # @9
            while size * 2 <= n and start % (size * 2) == 0:  # @10
                size *= 2  # @11
                prefix -= 1  # @12
            base = start  # @14
            text = ""  # @15
            for shift in (24,16,8,0):  # @16
                if shift < 24:  # @17
                    text += "."  # @18
                text += str((base >> shift) & 255)  # @20
            out.append(text + "/" + str(prefix))  # @22
            start += size  # @23
            n -= size  # @24
        return out  # @26
# %%
def solve(data, s):
    ip,n=data.line(),data.range(data.num(),1,1000)
    data.check(re.fullmatch("(0|[1-9][0-9]{0,2})([.](0|[1-9][0-9]{0,2})){3}",ip),"地址格式无效。")
    a=0
    for x in ip.split("."): a=a*256+data.range(int(x),0,255)
    data.check(a+n<=4294967296,"地址越界。")
    return s.ipToCIDR(a,n)
