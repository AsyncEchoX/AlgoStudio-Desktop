class Solution:  # @4 封装本题解法。
    def lengthLongestPath(self,input):  # @5
        best = 0  # @6
        prefix = [0]*(len(input)+2)  # @7
        for entry in input.splitlines():  # @8
            d = 0  # @9
            while ord(entry[d])==9:  # @10
                d += 1  # @11
            name = entry[d:]  # @13
            length = prefix[d]+len(name)  # @14
            prefix[d+1] = length+1  # @15
            if "." in name:  # @16
                best = max(best,length)  # @17
        return best  # @20
# %%
def solve(data,s):
    t=data.line()
    data.check(len(t)<=200,"演示串至多 200 字符。")
    limit=0
    for x in t.split(";"):
        name=x.lstrip(">")
        d=len(x)-len(name)
        data.check(d<=limit and name.strip() and all(c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789. _-" for c in name),"名称为空、含非法字符或缺少父目录。")
        limit=d if "." in name else d+1
    return s.lengthLongestPath(t.replace(";",chr(10)).replace(">",chr(9)))
