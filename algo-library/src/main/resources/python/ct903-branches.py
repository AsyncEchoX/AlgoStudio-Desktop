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
        part = [0] * (2)  # @25
        jobs = []  # @26
        for worker in range(0, 2):  # @27
            p = worker  # @28
            def work(p):  # @29
                local = 1 << start  # @30
                stack = []  # @31
                for v in range(0, n):  # @32
                    if v != start and v % 2 == p and (adj[start] & (1 << v)) != 0:  # @33
                        local |= 1 << v  # @34
                        stack.append(v)  # @35
                while stack:  # @38
                    u = stack.pop()  # @39
                    for v in range(0, n):  # @40
                        if (adj[u] & (1 << v)) != 0 and (local & (1 << v)) == 0:  # @41
                            local |= 1 << v  # @42
                            stack.append(v)  # @43
                part[p] = local  # @47
            job = threading.Thread(target=work, args=(p,))  # @48
            jobs.append(job)  # @- 保存线程引用。
            job.start()  # @- 运行当前分组。
        for id in range(0, 2):  # @50
            jobs[id].join()  # @51
        found = 0  # @53
        for id in range(0, 2):  # @54
            found |= part[id]  # @55
        seen |= found  # @57
        out = []  # @58
        for i in range(0, n):  # @59
            if (seen & (1 << i)) != 0:  # @60
                out.append(urls[i])  # @61
        return out  # @64
# %%
def solve(data, s):
    w,e=data.words(),data.grid();n=len(w)
    data.check(1<=n<=12 and len(set(w))==n,"网页数量或唯一性无效。")
    for x in w:data.check(len(x)<=80 and re.fullmatch("http:[/][/][a-z0-9]+([.-][a-z0-9]+)*(/[a-z0-9_./-]*)?",x),"网址无效。")
    data.check(len(e) <= 24 and (len(e) == 0 or len(e[0]) == 2),"链接矩阵格式无效。")
    for a,b in e:data.range(a,0,n-1);data.range(b,0,n-1)
    start=data.range(data.num(),0,n-1)
    return s.crawl(w,e,start)
