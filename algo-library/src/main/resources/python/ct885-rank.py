class Solution:  # @4 封装解法，每次处理一组独立输入。
    def topThreeSalaries(self, departments: list[int], labels: list[str], people: list[str], pay: list[int], team: list[int]) -> list[str]:  # @5
        n = len(people)  # @6
        d = len(departments)  # @7
        names = [""] * 101  # @8
        for i in range(0, d):  # @9
            names[departments[i]] = labels[i]  # @10
        out = []  # @12
        top = [[0]*3 for _ in range(101)]  # @13
        for id in departments:  # @14
            top[id] = [-1] * 3  # @15
        for i in range(0, n):  # @17
            id = team[i]  # @18
            v = pay[i]  # @19
            for r in range(0, 3):  # @20
                if v == top[id][r]:  # @21
                    break  # @22
                if v > top[id][r]:  # @24
                    old = top[id][r]  # @25
                    top[id][r] = v  # @26
                    v = old  # @27
        for u in range(1, 101):  # @31
            if names[u]:  # @32
                for i in range(0, n):  # @33
                    if team[i] == u:  # @34
                        if pay[i] >= top[u][2]:  # @35
                            row = names[u] + " " + people[i] + " " + str(pay[i])  # @36
                            out.append(row)  # @37
        return out  # @43
# %%
def solve(data, s):
    d,names,people,pay,team=data.ints(),data.words(),data.words(),data.ints(),data.ints()
    data.check(0<len(d)<=8 and len(d)==len(names)==len(set(d)),"部门信息无效。")
    data.check(len(people)==len(pay)==len(team)<=20,"员工信息长度不一致。")
    for x in d: data.range(x,1,100)
    for x in names+people: data.check(re.fullmatch("[a-zA-Z]{1,16}",x),"名称无效。")
    for x in pay: data.check(x>=0,"工资不能为负。")
    for x in team: data.check(x in d,"员工所属部门不存在。")
    return s.topThreeSalaries(d,names,people,pay,team)
