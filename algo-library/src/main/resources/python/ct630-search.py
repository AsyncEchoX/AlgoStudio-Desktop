class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:  # @5
        n = len(tickets)  # @6
        path = ["JFK"]  # @7
        a = tickets.copy()  # @8
        a.sort()  # @9
        used = [0] * (n + 1)  # @10
        via = [0] * (n + 1)  # @11
        cursor = [0] * (n + 1)  # @12
        d = 0  # @13
        while d >= 0 and d < n:  # @14
            if cursor[d] == n:  # @15
                path.pop()  # @16
                d -= 1  # @17
                if d >= 0:  # @18
                    used[via[d]] = 0  # @19
            else:  # @22
                i = cursor[d]  # @23
                cursor[d] += 1  # @24
                if used[i] == 0 and a[i][0] == path[d]:  # @25
                    used[i] = 1  # @26
                    via[d] = i  # @27
                    path.append(a[i][1])  # @28
                    d += 1  # @29
                    cursor[d] = 0  # @30
        return path  # @34
# %%
def solve(data, s):
    w = data.words()
    data.check(2<=len(w)<=12 and len(w)%2==0,"需要成对机场。")
    t = []
    for x in w: data.check(re.fullmatch("[A-Z]{3}",x),"代码无效。")
    for i in range(0,len(w),2): t.append(w[i:i+2])
    a = s.findItinerary(t)
    data.check(len(a)==len(t)+1,"没有完整行程。")
    for i in range(1,len(a)):
        data.check(a[i-1:i+1] in t, "没有完整行程。")
        t.remove(a[i-1:i+1])
    return a
