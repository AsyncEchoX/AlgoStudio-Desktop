import threading  # @- 启动五名独立工作线程并同步共享资源。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def dine(self, n: int) -> list[list[int]]:  # @5
        size = 25 * n  # @6
        log = [[0] * (3) for _ in range(size)]  # @7
        forks = [threading.Lock() for _ in range(5)]  # @8
        jobs = []  # @10
        for i in range(0, 5):  # @11
            p = i  # @12
            def work(p):  # @13
                left = (p + 1) % 5  # @14
                right = p  # @15
                for turn in range(0, n):  # @16
                    low = min(left, right)  # @17
                    high = max(left, right)  # @18
                    forks[low].acquire()  # @19
                    forks[high].acquire()  # @20
                    base = (p * n + turn) * 5  # @21
                    log[base+0] = [p,1,1]  # @22
                    log[base+1] = [p,2,1]  # @23
                    log[base+2] = [p,0,3]  # @24
                    log[base+3] = [p,1,2]  # @25
                    log[base+4] = [p,2,2]  # @26
                    forks[high].release()  # @27
                    forks[low].release()  # @28
            job = threading.Thread(target=work, args=(p,))  # @30
            jobs.append(job)  # @- 保存工作线程的引用。
            job.start()  # @- 启动当前工作线程。
        for job in jobs:  # @32
            job.join()  # @33
        for i in range(0, size):  # @35
            action = log[i]  # @36
        return log  # @38
# %%
def solve(data, s):
    n=data.range(data.num(),1,4)
    return s.dine(n)
