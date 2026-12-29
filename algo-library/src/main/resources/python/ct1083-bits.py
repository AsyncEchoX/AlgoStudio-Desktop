class Solution:  # @4 封装本题解法。
    def pathInZigZagTree(self,label):  # @5
        path=[]  # @6
        base=1  # @7
        depth=1  # @8
        while base<=label//2:  # @9
            base*=2  # @10
            depth+=1  # @11
        normal=3*base-1-label if depth%2==0 else label  # @13
        for level in range(1,depth+1):  # @14
            code=normal>>(depth-level)  # @15
            start=1<<(level-1)  # @16
            real=3*start-1-code if level%2==0 else code  # @17
            path.append(real)  # @18
        return path  # @20
# %%
def solve(data,s):
    return s.pathInZigZagTree(data.range(data.num(),1,1000000000))
