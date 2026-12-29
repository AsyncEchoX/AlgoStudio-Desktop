import bisect  # @- 利用有序列表定位新金额插入点。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def nthSalary(self, salary: list[int], k: int) -> str:  # @5
        n = len(salary)  # @6
        top = []  # @7
        for x in salary:  # @8
            if x not in top:  # @9
                bisect.insort(top,x)  # @10
                if len(top) > k:  # @11
                    top.pop(0)  # @12
        if len(top) == k:  # @16
            return str(top[0])  # @17
        return "null"  # @19
# %%
def solve(data, s):
    a,k=data.ints(),data.range(data.num(),1,2147483647)
    data.check(len(a) <= 40,"人数过多。")
    return s.nthSalary(a,k)
