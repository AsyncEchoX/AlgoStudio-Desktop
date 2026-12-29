class Solution:  # @4 封装解法，每次处理一组独立输入。
    def isPerfectSquare(self, x: int) -> bool:  # @5
        root = x  # @6
        while root > x // root:  # @7
            root = (root + x // root) // 2  # @8
        return root * root == x  # @10
# %%
def solve(data, s):
    x=data.range(data.num(),1,2147483647)
    return s.isPerfectSquare(x)
