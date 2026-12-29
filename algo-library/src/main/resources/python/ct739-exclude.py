class Solution:  # @4 封装解法，每次处理一组独立输入。
    def departmentHighestSalary(self, departments: list[int], labels: list[str], people: list[str], pay: list[int], team: list[int]) -> list[str]:  # @5
        n = len(people)  # @6
        d = len(departments)  # @7
        names = [""] * 101  # @8
        for i in range(0, d):  # @9
            names[departments[i]] = labels[i]  # @10
        out = []  # @12
        for u in range(1, 101):  # @13
            if names[u]:  # @14
                for i in range(0, n):  # @15
                    if team[i] == u:  # @16
                        higher = False  # @17
                        for j in range(0, n):  # @18
                            if team[j] == u and pay[j] > pay[i]:  # @19
                                higher = True  # @20
                        if higher == False:  # @23
                            row = names[u] + " " + people[i] + " " + str(pay[i])  # @24
                            out.append(row)  # @25
        return out  # @31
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
