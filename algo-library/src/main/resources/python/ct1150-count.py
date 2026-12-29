class Solution:  # @4 封装解法，每次处理一组独立输入。
    def medianSalary(self, ids: list[int], company: list[str], salary: list[int]) -> list[str]:  # @5
        n = len(ids)  # @6
        order = []  # @7
        for i in range(0, n):  # @8
            balance = 0  # @9
            for j in range(0, n):  # @10
                if i != j and company[i] == company[j]:  # @11
                    earlier = salary[j] < salary[i] or (salary[j] == salary[i] and ids[j] < ids[i])  # @12
                    balance += 1 if earlier else -1  # @13
            if abs(balance) <= 1:  # @16
                order.append(i)  # @17
        order.sort(key=lambda i:(company[i],salary[i],ids[i]))  # @20
        out = []  # @21
        for i in order:  # @22
            row = str(ids[i]) + " " + company[i] + " " + str(salary[i])  # @23
            out.append(row)  # @24
        return out  # @26
# %%
def solve(data, s):
    ids,company,salary=data.ints(),data.words(),data.ints()
    data.check(len(ids) <= 32 and len(ids) == len(company) and len(ids) == len(salary),"列长度无效。")
    data.check(len(set(ids))==len(ids),"员工编号重复。")
    for c in company:data.check(re.fullmatch("[A-Za-z]{1,16}",c),"公司名无效。")
    return s.medianSalary(ids,company,salary)
