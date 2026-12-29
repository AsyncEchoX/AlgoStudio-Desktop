class Solution:  # @4 封装解法，每次处理一组独立输入。
    def managers(self, ids: list[int], names: list[str], dept: list[str], boss: list[int]) -> list[str]:  # @5
        n = len(ids)  # @6
        freq = {}  # @7
        for x in boss:  # @8
            if x != 0:  # @9
                freq[x] = freq.get(x,0) + 1  # @10
        order = [0] * n  # @13
        for i in range(0, n):  # @14
            order[i] = i  # @15
        order.sort(key=lambda i: ids[i])  # @17
        out = []  # @18
        for i in order:  # @19
            reports = freq.get(ids[i],0)  # @20
            if reports >= 5:  # @21
                out.append(names[i])  # @22
        return out  # @25
# %%
def solve(data, s):
    ids,names,dept,boss=data.ints(),data.words(),data.words(),data.ints()
    data.check(len(ids) <= 32 and len(ids) == len(names) and len(ids) == len(dept) and len(ids) == len(boss),"各列数量必须相同且不超过三十二行。")
    seen=set(ids)
    data.check(len(seen)==len(ids) and all(i>0 for i in ids),"编号无效。")
    for i,b,x,y in zip(ids,boss,names,dept):
        data.check(b==0 or (b!=i and b in seen),"上级编号无效。")
        data.check(re.fullmatch("[A-Za-z]{1,20}",x) and re.fullmatch("[A-Za-z]{1,20}",y),"姓名或部门无效。")
    return s.managers(ids,names,dept,boss)
