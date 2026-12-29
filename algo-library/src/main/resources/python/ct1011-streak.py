class Solution:  # @4 封装本题解法。
    def containsPattern(self,arr,m,k):  # @5
        need=m*(k-1)  # @6
        streak=0  # @7
        for i in range(m,len(arr)):  # @8
            if arr[i]==arr[i-m]:  # @9
                streak+=1  # @10
            else:  # @11
                streak=0  # @12
            if streak>=need:  # @14
                return True  # @15
        return False  # @18
# %%
def solve(data,s):
    a=data.ints()
    data.check(2<=len(a)<=100,"数量应为 2 至 100 项。")
    for x in a:
        data.range(x,1,100)
    return s.containsPattern(a,data.range(data.num(),1,100),data.range(data.num(),2,100))
