class Solution:  # @4 封装本题解法。
    def sortArrayByParityII(self, a):  # @5
        out = [0] * len(a)  # @6
        pos = [0, 1]  # @7
        for x in a:  # @8
            p = x % 2  # @9
            out[pos[p]] = x  # @10
            pos[p] += 2  # @11
        return out  # @13
# %%
def solve(data,s):
    a=data.ints()
    odd=sum(data.range(x,0,1000)%2 for x in a)
    data.check(len(a)<=32 and 2*odd==len(a),"长度至多 32，奇偶各半。")
    return s.sortArrayByParityII(a)
