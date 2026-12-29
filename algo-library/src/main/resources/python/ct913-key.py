class Solution:  # @4 封装本题解法。
    def frequencySort(self,a):  # @5
        freq = {}  # @6
        for x in a:  # @7
            freq[x] = freq.get(x,0)+1  # @8
        order = list(a)  # @10
        order.sort(key=lambda x:(freq[x],-x))  # @11
        for i in range(len(order)):  # @12
            a[i] = order[i]  # @13
        return a  # @15
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,-100,100)
    return s.frequencySort(a)
