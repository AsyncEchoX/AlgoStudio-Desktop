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
        reach = [[0] * (n) for _ in range(n)]  # @16
        local = [0] * (n)  # @17
        for i in range(0, n):  # @18
            if host[i] == host[start]:  # @19
                local[i] = 1  # @20
                reach[i][i] = 1  # @21
        for p in links:  # @24
            if local[p[0]] == 1 and local[p[1]] == 1:  # @25
                reach[p[0]][p[1]] = 1  # @26
        for k in range(0, n):  # @29
            for i in range(0, n):  # @30
                for j in range(0, n):  # @31
                    if reach[i][k] == 1 and reach[k][j] == 1 and reach[i][j] == 0:  # @32
                        reach[i][j] = 1  # @33
        out = []  # @38
        for i in range(0, n):  # @39
            if reach[start][i] == 1:  # @40
                out.append(urls[i])  # @41
        return out  # @44
# %%
def solve(data, s):
    w,e=data.words(),data.grid();n=len(w)
    data.check(1<=n<=12 and len(set(w))==n,"网页数量或唯一性无效。")
    for x in w:data.check(len(x)<=80 and re.fullmatch("http:[/][/][a-z0-9]+([.-][a-z0-9]+)*(/[a-z0-9_./-]*)?",x),"网址无效。")
    data.check(len(e) <= 24 and (len(e) == 0 or len(e[0]) == 2),"链接矩阵格式无效。")
    for a,b in e:data.range(a,0,n-1);data.range(b,0,n-1)
    start=data.range(data.num(),0,n-1)
    return s.crawl(w,e,start)
