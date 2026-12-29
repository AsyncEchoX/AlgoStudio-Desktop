class Solution:  # @4 封装本题解法。
    def movieRating(self,titles,users,data):  # @5
        m=len(titles)  # @6
        n=len(users)  # @7
        who=0  # @8
        best=-1  # @9
        for i in range(n):  # @10
            hits=0  # @11
            for row in data:  # @12
                if row[1]==i+1:  # @13
                    hits+=1  # @14
            if hits>best or (hits==best and users[i]<users[who]):  # @17
                who=i  # @18
                best=hits  # @19
        film=0  # @22
        rank=-1  # @23
        for i in range(m):  # @24
            hits=0  # @25
            sum=0  # @26
            for row in data:  # @27
                if row[0]==i+1 and 20200201<=row[3]<=20200229:  # @28
                    hits+=1  # @29
                    sum+=row[2]  # @30
            if hits>0:  # @33
                score=1600*sum//hits  # @34
                if score>rank or (score==rank and titles[i]<titles[film]):  # @35
                    film=i  # @36
                    rank=score  # @37
        return [users[who],titles[film]]  # @41
# %%
def solve(data,s):
    titles=data.words()
    users=data.words()
    for a in (titles,users):
        data.check(1<=len(a)<=24,"电影和用户各 1 至 24 项。")
        data.check(len(set(a))==len(a) and all(1<=len(v)<=32 and v.isascii() and v.isalpha() for v in a),"名称为 1 至 32 个英文字母，各行内唯一。")
    ratings=data.grid()
    data.check(len(ratings)<=40,"至多四十个评分。")
    seen=set()
    feb=False
    for r in ratings:
        data.check(len(r)==4,"每条记录应有四个整数。")
        m,u,score,d=r
        data.range(m,1,len(titles))
        data.range(u,1,len(users))
        data.check((m,u) not in seen,"每位用户对同一电影至多评分一次。")
        seen.add((m,u))
        data.range(score,1,5)
        data.range(d,10000101,99991231)
        y=d//10000
        month=data.range(d//100%100,1,12)
        leap=(y%400==0 or (y%4==0 and y%100!=0))
        days=[0,31,28+leap,31,30,31,30,31,31,30,31,30,31]
        data.range(d%100,1,days[month])
        if d//100==202002:
            feb=True
    data.check(feb,"2020 年二月必须有评分。")
    return s.movieRating(titles,users,ratings)
