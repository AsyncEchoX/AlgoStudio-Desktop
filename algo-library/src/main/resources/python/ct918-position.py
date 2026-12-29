class Solution:  # @4 封装解法，每次处理一组独立输入。
    def canFormArray(self, arr: list[int], pieces: list[list[int]]) -> bool:  # @5
        n = len(arr)  # @6
        where = [0] * (101)  # @7
        for i in range(0, n):  # @8
            where[arr[i]] = i + 1  # @9
        for part in pieces:  # @11
            start = where[part[0]]  # @12
            if start == 0:  # @13
                return False  # @14
            size = len(part)  # @16
            for j in range(1, size):  # @17
                if where[part[j]] != start + j:  # @18
                    return False  # @19
        return True  # @23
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
