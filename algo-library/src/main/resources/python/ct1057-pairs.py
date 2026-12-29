class Solution:  # @4 封装本题解法。
    def aboveManager(self,ids,names,salary,manager):  # @5
        out=[]  # @6
        chosen=[]  # @7
        n=len(ids)  # @8
        for i in range(n):  # @9
            for j in range(n):  # @10
                if manager[i]==ids[j] and salary[i]>salary[j]:  # @11
                    chosen.append(i)  # @12
        chosen.sort(key=lambda i:ids[i])  # @16
        for i in chosen:  # @17
            out.append(names[i])  # @18
        return out  # @20
# %%
def solve(data,s):
    ids=data.ints()
    names=data.words()
    salary=data.ints()
    manager=data.ints()
    n=len(ids)
    data.check(n<=40 and len(names)==len(salary)==len(manager)==n,"四行应等长，人数不超过 40。")
    data.check(len(set(ids))==n and all(i>0 for i in ids),"员工编号应为不重复的正整数。")
    data.check(all(1<=len(s)<=32 and s.isascii() and s.isalpha() for s in names),"姓名应为 1 至 32 个英文字母。")
    for i,m in enumerate(manager):
        data.check(m==0 or m in ids and m!=ids[i],"经理应为其他员工，无经理写 0。")
    return s.aboveManager(ids,names,salary,manager)
