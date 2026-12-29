class Solution:  # @4 封装本题解法。
    def verifyPreorder(self,a):  # @5
        stack = []  # @6
        low = 0  # @7
        for x in a:  # @8
            if x <= low:  # @9
                return False  # @10
            while stack and stack[-1] < x:  # @12
                low = stack.pop()  # @13
            stack.append(x)  # @15
        return True  # @17
# %%
def solve(data,s):
    a=data.ints()
    data.check(len(a)<=40 and len(set(a))==len(a),"至多 40 项且数值互异。")
    for x in a:
        data.range(x,1,10000)
    return s.verifyPreorder(a)
