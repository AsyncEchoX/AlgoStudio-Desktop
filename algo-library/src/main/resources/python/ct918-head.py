class Solution:  # @4 封装解法，每次处理一组独立输入。
    def canFormArray(self, arr: list[int], pieces: list[list[int]]) -> bool:  # @5
        n = len(arr)  # @6
        head = [0] * (101)  # @7
        m = len(pieces)  # @8
        for i in range(0, m):  # @9
            first = pieces[i][0]  # @10
            head[first] = i + 1  # @11
        pos = 0  # @13
        while pos < n:  # @14
            id = head[arr[pos]] - 1  # @15
            if id < 0:  # @16
                return False  # @17
            for x in pieces[id]:  # @19
                if pos >= n or arr[pos] != x:  # @20
                    return False  # @21
                pos += 1  # @23
        return True  # @26
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=32,"数据尺寸无效。")
    for x in a: data.range(x,1,100)
    l=data.ints()
    data.check(len(l)>=1 and len(l)<=32,"数据尺寸无效。")
    for x in l: data.range(x,1,32)
    b=data.ints()
    data.check(len(b)>=1 and len(b)<=32,"数据尺寸无效。")
    for x in b: data.range(x,1,100)
    data.check(len(set(a))==len(a)==len(b)==len(set(b))==sum(l),"片段长度或元素唯一性无效。")
    pieces=[];pos=0
    for size in l:
        pieces.append(b[pos:pos+size])
        pos+=size
    return s.canFormArray(a,pieces)
