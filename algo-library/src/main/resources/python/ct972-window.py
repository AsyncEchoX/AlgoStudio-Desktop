class Solution:  # @4 封装解法，每次处理一组独立输入。
    def lastPassenger(self, ids: list[int], names: list[str], weight: list[int], turn: list[int]) -> str:  # @5
        n = len(ids)  # @6
        last = -1  # @7
        order = [0] * (n)  # @8
        for i in range(0, n):  # @9
            order[turn[i] - 1] = i  # @10
        used = 0  # @12
        for i in order:  # @13
            if weight[i] > 1000 - used:  # @14
                break  # @15
            used += weight[i]  # @17
            last = i  # @18
        return names[last]  # @20
# %%
def solve(data, s):
    id,names,w,t=data.ints(),data.words(),data.ints(),data.ints()
    data.check(len(id) >= 1 and len(id) <= 32 and len(id) == len(names) and len(id) == len(w) and len(id) == len(t),"四列长度无效。")
    n=len(id);data.check(len(set(id))==n and len(set(t))==n,"乘客编号或轮次重复。")
    for name,x,y in zip(names,w,t):data.check(re.fullmatch("[a-zA-Z]{1,16}",name) and 1<=y<=n and x>0 and (y!=1 or x<=1000),"乘客信息无效。")
    return s.lastPassenger(id,names,w,t)
