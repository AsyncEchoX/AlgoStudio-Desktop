import threading  # @- 启动五名独立工作线程并同步共享资源。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def dine(self, n: int) -> list[list[int]]:  # @5
        size = 25 * n  # @6
        log = [[0] * (3) for _ in range(size)]  # @7
        busy = [0] * (5)  # @8
        lock = threading.RLock()  # @9
        ready = threading.Condition(lock)  # @10
        jobs = []  # @11
        for i in range(0, 5):  # @12
            p = i  # @13
            def work(p):  # @14
                left = (p + 1) % 5  # @15
                right = p  # @16
                for turn in range(0, n):  # @17
                    ready.acquire()  # @18
                    while busy[left] == 1 or busy[right] == 1:  # @19
                        ready.wait()  # @20
                    busy[left] = busy[right] = 1  # @22
                    ready.release()  # @23
                    base = (p * n + turn) * 5  # @24
                    log[base+0] = [p,1,1]  # @25
                    log[base+1] = [p,2,1]  # @26
                    log[base+2] = [p,0,3]  # @27
                    log[base+3] = [p,1,2]  # @28
                    log[base+4] = [p,2,2]  # @29
                    ready.acquire()  # @30
                    busy[left] = busy[right] = 0  # @31
                    ready.notify_all()  # @32
                    ready.release()  # @33
            job = threading.Thread(target=work, args=(p,))  # @35
            jobs.append(job)  # @- 保存工作线程的引用。
            job.start()  # @- 启动当前工作线程。
        for job in jobs:  # @37
            job.join()  # @38
        for i in range(0, size):  # @40
            action = log[i]  # @41
        return log  # @43
# %%
def solve(data, s):
    n=data.range(data.num(),1,4)
    return s.dine(n)
