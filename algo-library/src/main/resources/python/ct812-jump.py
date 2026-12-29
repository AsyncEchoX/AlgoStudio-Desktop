class Solution:  # @4 封装本题解法。
    def decodeAtIndex(self, s: str, k: int) -> str:  # @5
        pos = k - 1  # @6
        n = len(s)  # @7
        lens = [0] * (n + 1)  # @8
        end = 0  # @9
        while lens[end] <= pos:  # @10
            ch = s[end]  # @11
            if ch >= 'a':  # @12
                lens[end + 1] = lens[end] + 1  # @13
            else:  # @14
                lens[end + 1] = lens[end] * int(ch)  # @15
            end += 1  # @17
        while end > 0:  # @19
            lo = 1  # @20
            hi = end  # @21
            while lo < hi:  # @22
                mid = (lo + hi) // 2  # @23
                if lens[mid] > pos:  # @24
                    hi = mid  # @25
                else:  # @26
                    lo = mid + 1  # @27
            i = lo - 1  # @30
            if s[i] >= 'a':  # @31
                return s[i]  # @32
            pos %= lens[i]  # @34
            end = i  # @35
        return ""  # @37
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
