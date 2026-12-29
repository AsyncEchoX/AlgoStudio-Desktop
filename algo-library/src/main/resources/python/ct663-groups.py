class Solution:  # @4 封装解法，每次处理一组独立输入。
    def reverseBits(self, x: int) -> int:  # @5
        masks = [0x55555555,0x33333333,0x0f0f0f0f,0x00ff00ff,0x0000ffff]  # @6
        width = 1  # @7
        for mask in masks:  # @8
            lo = (x & mask) << width  # @9
            hi = (x >> width) & mask  # @10
            x = lo | hi  # @11
            width *= 2  # @12
        return x  # @14
# %%
def solve(data, s):
    t=data.line()
    data.check(re.fullmatch("[0-9]{1,10}",t),"需要一至十位十进制数字。")
    x=int(t)
    data.check(x<=4294967295,"超出无符号范围。")
    return s.reverseBits(x)
