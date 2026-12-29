class Solution:  # @4 封装解法，每次处理一组独立输入。
    def ipToCIDR(self, start: int, n: int) -> list[str]:  # @5
        out = []  # @6
        end = start + n  # @7
        stack = []  # @8
        stack.append((0,4294967296,0))  # @9
        while stack:  # @10
            item = stack.pop()  # @11
            base = item[0]  # @12
            size = item[1]  # @13
            prefix = item[2]  # @14
            if base < end and base + size > start:  # @15
                if start <= base and base + size <= end:  # @16
                    text = ""  # @17
                    for shift in (24,16,8,0):  # @18
                        if shift < 24:  # @19
                            text += "."  # @20
                        text += str((base >> shift) & 255)  # @22
                    out.append(text + "/" + str(prefix))  # @24
                else:  # @26
                    half = size // 2  # @27
                    stack.append((base+half,half,prefix+1))  # @28
                    stack.append((base,half,prefix+1))  # @29
        return out  # @33
# %%
def solve(data, s):
    ip,n=data.line(),data.range(data.num(),1,1000)
    data.check(re.fullmatch("(0|[1-9][0-9]{0,2})([.](0|[1-9][0-9]{0,2})){3}",ip),"地址格式无效。")
    a=0
    for x in ip.split("."): a=a*256+data.range(int(x),0,255)
    data.check(a+n<=4294967296,"地址越界。")
    return s.ipToCIDR(a,n)
