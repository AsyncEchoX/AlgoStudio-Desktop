class Solution:  # @4 封装解法，每次处理一组独立输入。
    def secondHighestSalary(self, salary: list[int]) -> str:  # @5
        n = len(salary)  # @6
        first = -2147483649  # @7
        second = -2147483649  # @8
        for i in range(0, n):  # @9
            x = salary[i]  # @10
            if x > first:  # @11
                second = first  # @12
                first = x  # @13
            else:  # @15
                if x < first and x > second:  # @16
                    second = x  # @17
        if second >= -2147483648:  # @21
            return str(second)  # @22
        return "null"  # @24
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)<=32,"最多三十二条记录。")
    return s.secondHighestSalary(a)
