class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:  # @5
        n = len(tickets)  # @6
        path = ["JFK"]  # @7
        flights = {}  # @8
        for pair in tickets:  # @9
            flights.setdefault(pair[0], []).append(pair[1])  # @10
        airports = sorted(flights)  # @12
        for airport in airports:  # @13
            flights[airport].sort(reverse=True)  # @14
        out = []  # @16
        while path:  # @17
            here = path[-1]  # @18
            edges = flights.get(here, [])  # @19
            if not edges:  # @20
                out.append(path.pop())  # @21
            else:  # @23
                path.append(edges.pop())  # @24
        out.reverse()  # @27
        return out  # @28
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
