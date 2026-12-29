class Solution:  # @4 封装解法，每次处理一组独立输入。
    def medianSalary(self, ids: list[int], company: list[str], salary: list[int]) -> list[str]:  # @5
        n = len(ids)  # @6
        order = []  # @7
        for i in range(0, n):  # @8
            order.append(i)  # @9
        order.sort(key=lambda i:(company[i],salary[i],ids[i]))  # @11
        out = []  # @12
        lo = 0  # @13
        while lo < n:  # @14
            hi = lo + 1  # @15
            while hi < n and company[order[lo]] == company[order[hi]]:  # @16
                hi += 1  # @17
            left = lo + (hi - lo - 1) // 2  # @19
            right = lo + (hi - lo) // 2  # @20
            for p in range(left, right + 1):  # @21
                i = order[p]  # @22
                row = str(ids[i]) + " " + company[i] + " " + str(salary[i])  # @23
                out.append(row)  # @24
            lo = hi  # @26
        return out  # @28
# %%
def solve(data, s):
    ids,company,salary=data.ints(),data.words(),data.ints()
    data.check(len(ids) <= 32 and len(ids) == len(company) and len(ids) == len(salary),"列长度无效。")
    data.check(len(set(ids))==len(ids),"员工编号重复。")
    for c in company:data.check(re.fullmatch("[A-Za-z]{1,16}",c),"公司名无效。")
    return s.medianSalary(ids,company,salary)
