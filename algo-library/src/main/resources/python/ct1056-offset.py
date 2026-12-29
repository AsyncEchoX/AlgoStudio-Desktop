class Solution:  # @4 封装解法，每次处理一组独立输入。
    def nthSalary(self, salary: list[int], k: int) -> str:  # @5
        n = len(salary)  # @6
        salary.sort()  # @7
        rank = 0  # @8
        for step in range(0, n):  # @9
            i = n - 1 - step  # @10
            if step == 0 or salary[i] != salary[i + 1]:  # @11
                rank += 1  # @12
                if rank == k:  # @13
                    return str(salary[i])  # @14
        return "null"  # @18
# %%
def solve(data, s):
    a,k=data.ints(),data.range(data.num(),1,2147483647)
    data.check(len(a) <= 40,"人数过多。")
    return s.nthSalary(a,k)
