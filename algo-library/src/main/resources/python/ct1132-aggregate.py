class Solution:  # @4 封装本题解法。
    def movieRating(self,titles,users,data):  # @5
        m=len(titles)  # @6
        n=len(users)  # @7
        freq=[0]*n  # @8
        total=[0]*m  # @9
        count=[0]*m  # @10
        for row in data:  # @11
            u=row[1]-1  # @12
            freq[u]+=1  # @13
            if row[3]//100==202002:  # @14
                i=row[0]-1  # @15
                total[i]+=row[2]  # @16
                count[i]+=1  # @17
        who=0  # @20
        for i in range(1,n):  # @21
            if freq[i]>freq[who] or (freq[i]==freq[who] and users[i]<users[who]):  # @22
                who=i  # @23
        film=-1  # @26
        for i in range(m):  # @27
            if count[i]>0:  # @28
                diff=1 if film<0 else total[i]*count[film]-total[film]*count[i]  # @29
                if diff>0 or (diff==0 and titles[i]<titles[film]):  # @30
                    film=i  # @31
        return [users[who],titles[film]]  # @35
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
