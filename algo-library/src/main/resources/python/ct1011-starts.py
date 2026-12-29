class Solution:  # @4 封装本题解法。
    def containsPattern(self,arr,m,k):  # @5
        width=m*k  # @6
        n=len(arr)  # @7
        for start in range(n-width+1):  # @8
            offset=m  # @9
            while offset<width:  # @10
                ref=start+offset%m  # @11
                if arr[start+offset]!=arr[ref]:  # @12
                    break  # @13
                offset+=1  # @15
            if offset==width:  # @17
                return True  # @18
        return False  # @21
# %%
def solve(data,s):
    a=data.ints()
    data.check(2<=len(a)<=100,"数量应为 2 至 100 项。")
    for x in a:
        data.range(x,1,100)
    return s.containsPattern(a,data.range(data.num(),1,100),data.range(data.num(),2,100))
