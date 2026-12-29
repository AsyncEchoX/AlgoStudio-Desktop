from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def crawl(self, urls: list[str], links: list[list[int]], start: int) -> list[str]:  # @5
        n = len(urls)  # @6
        host = [""] * n  # @7
        for i in range(0, n):  # @8
            url = urls[i]  # @9
            end = url.find('/', 7)  # @10
            if end < 0:  # @11
                end = len(url)  # @12
            host[i] = url[7:end]  # @14
        seen = [0] * (n)  # @16
        seen[start] = 1  # @17
        q = deque()  # @18
        q.append(start)  # @19
        while q:  # @20
            u = q.popleft()  # @21
            for p in links:  # @22
                if p[0] == u:  # @23
                    v = p[1]  # @24
                    if seen[v] == 0 and host[v] == host[start]:  # @25
                        seen[v] = 1  # @26
                        q.append(v)  # @27
        out = []  # @32
        for i in range(0, n):  # @33
            if seen[i] == 1:  # @34
                out.append(urls[i])  # @35
        return out  # @38
# %%
def solve(data, s):
    w,e=data.words(),data.grid();n=len(w)
    data.check(1<=n<=12 and len(set(w))==n,"网页数量或唯一性无效。")
    for x in w:data.check(len(x)<=80 and re.fullmatch("http:[/][/][a-z0-9]+([.-][a-z0-9]+)*(/[a-z0-9_./-]*)?",x),"网址无效。")
    data.check(len(e) <= 24 and (len(e) == 0 or len(e[0]) == 2),"链接矩阵格式无效。")
    for a,b in e:data.range(a,0,n-1);data.range(b,0,n-1)
    start=data.range(data.num(),0,n-1)
    return s.crawl(w,e,start)
