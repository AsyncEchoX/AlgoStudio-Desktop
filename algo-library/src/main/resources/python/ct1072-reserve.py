class Solution:  # @4 封装本题解法。
    def minimumEffort(self, tasks: list[list[int]]) -> int:  # @5
        n = len(tasks)  # @6
        order = tasks.copy()  # @7
        order.sort(key=lambda a: a[1] - a[0], reverse=True)  # @8
        spent = 0  # @9
        need = 0  # @10
        for i in range(0, n):  # @11
            bound = spent + order[i][1]  # @12
            need = max(need, bound)  # @13
            spent += order[i][0]  # @14
        return need  # @16
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,10)
    data.range(len(a[0]),2,2)
    for row in a:
        for v in row:
            data.range(v,1,10000)
    for row in a: data.check(row[0]<=row[1],"消耗不能超过门槛。")
    return s.minimumEffort(a)
