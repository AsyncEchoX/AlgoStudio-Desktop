class Solution:  # @4 封装解法，每次处理一组独立输入。
    def reverseBits(self, x: int) -> int:  # @5
        answer = 0  # @6
        for i in range(0, 32):  # @7
            bit = x & 1  # @8
            answer = (answer << 1) | bit  # @9
            x >>= 1  # @10
        return answer  # @12
# %%
def solve(data, s):
    t=data.line()
    data.check(re.fullmatch("[0-9]{1,10}",t),"需要一至十位十进制数字。")
    x=int(t)
    data.check(x<=4294967295,"超出无符号范围。")
    return s.reverseBits(x)
