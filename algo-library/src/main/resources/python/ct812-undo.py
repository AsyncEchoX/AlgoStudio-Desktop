class Solution:  # @4 封装本题解法。
    def decodeAtIndex(self, s: str, k: int) -> str:  # @5
        pos = k - 1  # @6
        size = 0  # @7
        i = 0  # @8
        while size <= pos:  # @9
            ch = s[i]  # @10
            if ch >= 'a':  # @11
                size += 1  # @12
            else:  # @13
                size *= int(ch)  # @14
            i += 1  # @16
        while i > 0:  # @18
            i -= 1  # @19
            ch = s[i]  # @20
            if ch >= 'a':  # @21
                size -= 1  # @22
                if pos == size:  # @23
                    return ch  # @24
            else:  # @26
                size //= int(ch)  # @27
                pos %= size  # @28
        return ""  # @31
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),2,100)
    data.check(all(ch in "abcdefghijklmnopqrstuvwxyz23456789" for ch in a),"请检查字符串字符。")
    b = data.range(data.num(),1,1000000000)
    size=0
    for ch in a:
        data.check(ch>='a' or size>0,"首位应为字母。")
        if size<b:
            size=size+1 if ch>='a' else size*int(ch)
    data.check(b<=size,"位置超出解码长度。")
    return s.decodeAtIndex(a, b)
