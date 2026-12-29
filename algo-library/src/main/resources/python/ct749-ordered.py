class Solution:  # @4 封装解法，每次处理一组独立输入。
    def secondHighestSalary(self, salary: list[int]) -> str:  # @5
        n = len(salary)  # @6
        salary.sort()  # @7
        for i in range(n - 2, -1, -1):  # @8
            if salary[i] < salary[n - 1]:  # @9
                return str(salary[i])  # @10
        return "null"  # @13
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)<=32,"最多三十二条记录。")
    return s.secondHighestSalary(a)
