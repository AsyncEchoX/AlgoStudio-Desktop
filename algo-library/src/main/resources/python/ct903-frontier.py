import threading  # @- 使用工作线程运行独立的站内搜索任务。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def crawl(self, urls: list[str], links: list[list[int]], start: int) -> list[str]:  # @5
        n = len(urls)  # @6
        host = [""] * n  # @7
        for i in range(0, n):  # @8
            t = urls[i]  # @9
            end = t.find('/', 7)  # @10
            if end < 0:  # @11
                end = len(t)  # @12
            host[i] = t[7:end]  # @14
        adj = [0] * (n)  # @16
        for e in links:  # @17
            src = e[0]  # @18
            dst = e[1]  # @19
            if host[src] == host[start] and host[dst] == host[start]:  # @20
                adj[src] |= 1 << dst  # @21
        seen = 1 << start  # @24
        frontier = seen  # @25
        while frontier != 0:  # @26
            snapshot = frontier  # @27
            part = [0] * (2)  # @28
            jobs = []  # @29
            for worker in range(0, 2):  # @30
                p = worker  # @31
                def work(p):  # @32
                    found = 0  # @33
                    for u in range(0, n):  # @34
                        if u % 2 == p and (snapshot & (1 << u)) != 0:  # @35
                            found |= adj[u]  # @36
                    part[p] = found  # @39
                job = threading.Thread(target=work, args=(p,))  # @40
                jobs.append(job)  # @- 保存线程引用。
                job.start()  # @- 运行当前分组。
            for id in range(0, 2):  # @42
                jobs[id].join()  # @43
            found = 0  # @45
            for id in range(0, 2):  # @46
                found |= part[id]  # @47
            frontier = found & (found ^ seen)  # @49
            seen |= frontier  # @50
        out = []  # @52
        for i in range(0, n):  # @53
            if (seen & (1 << i)) != 0:  # @54
                out.append(urls[i])  # @55
        return out  # @58
# %%
def solve(data, s):
    w,e=data.words(),data.grid();n=len(w)
    data.check(1<=n<=12 and len(set(w))==n,"网页数量或唯一性无效。")
    for x in w:data.check(len(x)<=80 and re.fullmatch("http:[/][/][a-z0-9]+([.-][a-z0-9]+)*(/[a-z0-9_./-]*)?",x),"网址无效。")
    data.check(len(e) <= 24 and (len(e) == 0 or len(e[0]) == 2),"链接矩阵格式无效。")
    for a,b in e:data.range(a,0,n-1);data.range(b,0,n-1)
    start=data.range(data.num(),0,n-1)
    return s.crawl(w,e,start)
