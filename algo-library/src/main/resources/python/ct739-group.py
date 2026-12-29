class Solution:  # @4 封装解法，每次处理一组独立输入。
    def departmentHighestSalary(self, departments: list[int], labels: list[str], people: list[str], pay: list[int], team: list[int]) -> list[str]:  # @5
        n = len(people)  # @6
        d = len(departments)  # @7
        names = [""] * 101  # @8
        for i in range(0, d):  # @9
            names[departments[i]] = labels[i]  # @10
        out = []  # @12
        best = [0] * (101)  # @13
        ids = []  # @14
        for i in range(0, 101):  # @15
            ids.append([])  # @16
        for i in range(0, n):  # @18
            u = team[i]  # @19
            if pay[i] > best[u]:  # @20
                best[u] = pay[i]  # @21
                ids[u].clear()  # @22
            if pay[i] == best[u]:  # @24
                ids[u].append(i)  # @25
        for u in range(1, 101):  # @28
            for i in ids[u]:  # @29
                row = names[u] + " " + people[i] + " " + str(pay[i])  # @30
                out.append(row)  # @31
        return out  # @34
# %%
def solve(data, s):
    d,names,people,pay,team=data.ints(),data.words(),data.words(),data.ints(),data.ints()
    data.check(0<len(d)<=8 and len(d)==len(names)==len(set(d)),"部门信息无效。")
    data.check(len(people)==len(pay)==len(team)<=20,"员工信息长度不一致。")
    for x in d: data.range(x,1,100)
    for x in names+people: data.check(re.fullmatch("[a-zA-Z]{1,16}",x),"名称无效。")
    for x in pay: data.check(x>=0,"工资不能为负。")
    for x in team: data.check(x in d,"员工所属部门不存在。")
    return s.departmentHighestSalary(d,names,people,pay,team)
