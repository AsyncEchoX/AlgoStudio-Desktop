class Solution:  # @4 封装本题解法。
    def lengthLongestPath(self,input):  # @5
        best = 0  # @6
        stack = []  # @7
        total = 0  # @8
        for entry in input.splitlines():  # @9
            d = 0  # @10
            while ord(entry[d])==9:  # @11
                d += 1  # @12
            name = entry[d:]  # @14
            while len(stack)>d:  # @15
                total -= stack.pop()  # @16
            stack.append(len(name))  # @18
            total += len(name)  # @19
            length = total+d  # @20
            if "." in name:  # @21
                best = max(best,length)  # @22
        return best  # @25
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
