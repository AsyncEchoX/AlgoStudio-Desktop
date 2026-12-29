class Solution:  # @4 封装本题解法。
    def smallestSufficientTeam(self, reqSkills: list[str], people: list[list[str]]) -> list[int]:  # @5
        m = len(reqSkills)  # @6
        n = len(people)  # @7
        full = (1 << m) - 1  # @8
        skills = [0] * (n)  # @9
        for i in range(0, n):  # @10
            for j in range(0, m):  # @11
                if reqSkills[j] in people[i]:  # @12
                    skills[i] |= 1 << j  # @13
        limit = 1 << n  # @17
        cover = [0] * (limit)  # @18
        best = limit - 1  # @19
        size = n  # @20
        for mask in range(1, limit):  # @21
            prev = mask & (mask - 1)  # @22
            i = (mask & -mask).bit_length() - 1  # @23
            cover[mask] = cover[prev] | skills[i]  # @24
            if cover[mask] == full:  # @25
                count = mask.bit_count()  # @26
                if count < size:  # @27
                    best = mask  # @28
                    size = count  # @29
        answer = [0] * best.bit_count()  # @33
        pos = 0  # @34
        for i in range(0, n):  # @35
            if (best & (1 << i)) != 0:  # @36
                answer[pos] = i  # @37
                pos += 1  # @38
        return answer  # @41
# %%
def solve(data, s):
    req=data.words()
    data.range(len(req),1,10)
    wanted=set(req)
    data.check(len(wanted)==len(req) and all(len(x)<=16 and all('a'<=c<='z' for c in x) for x in req),"所需技能应为不同的小写单词。")
    n=data.range(data.num(),1,12)
    people=[]
    seen=set()
    for _ in range(n):
        row=data.words()
        data.check(set(row)<=wanted and len(set(row))==len(row),"请核对技能名。")
        people.append(row)
        seen.update(row)
    data.check(seen==wanted,"技能无法覆盖。")
    return s.smallestSufficientTeam(req,people)
