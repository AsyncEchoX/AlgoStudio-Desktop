class Solution:  # @4 封装本题解法。
    def pathInZigZagTree(self,label):  # @5
        path=[]  # @6
        base=1  # @7
        depth=1  # @8
        while base<=label//2:  # @9
            base*=2  # @10
            depth+=1  # @11
        while depth>0:  # @13
            path.append(label)  # @14
            mirror=3*base-1-label  # @15
            label=mirror//2  # @16
            base//=2  # @17
            depth-=1  # @18
        path.reverse()  # @20
        return path  # @21
# %%
def solve(data,s):
    return s.pathInZigZagTree(data.range(data.num(),1,1000000000))
