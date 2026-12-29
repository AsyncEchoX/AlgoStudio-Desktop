class Solution:  # @4 封装本题解法。
    def sortArrayByParityII(self, a):  # @5
        n = len(a)  # @6
        for i in range(n):  # @7
            j = i  # @8
            while a[j] % 2 != i % 2:  # @9
                j += 1  # @10
            x = a[j]  # @12
            while j > i:  # @13
                a[j] = a[j - 1]  # @14
                j -= 1  # @15
            a[i] = x  # @17
        return a  # @19
# %%
def solve(data,s):
    a=data.ints()
    odd=sum(data.range(x,0,1000)%2 for x in a)
    data.check(len(a)<=32 and 2*odd==len(a),"长度至多 32，奇偶各半。")
    return s.sortArrayByParityII(a)
