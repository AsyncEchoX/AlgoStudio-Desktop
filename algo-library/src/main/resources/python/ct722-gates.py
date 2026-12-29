import threading  # @- 启动三个具有独立角色的工作线程。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def zeroEvenOdd(self, n: int) -> str:  # @5
        size = 2 * n  # @6
        owner = [0] * (size)  # @7
        for i in range(0, size):  # @8
            owner[i] = 0 if i % 2 == 0 else 1 + (i // 2) % 2  # @9
        log = []  # @11
        gates = [threading.Semaphore(0) for _ in range(3)]  # @12
        gates[owner[0]].release()  # @14
        jobs = []  # @15
        for r in range(0, 3):  # @16
            role = r  # @17
            def work(role):  # @18
                for i in range(0, size):  # @19
                    if owner[i] != role:  # @20
                        continue  # @21
                    gates[role].acquire()  # @23
                    token = "0" if role == 0 else str(i // 2 + 1)  # @24
                    log.append(token)  # @25
                    if i + 1 < size:  # @26
                        gates[owner[i + 1]].release()  # @27
            job = threading.Thread(target=work, args=(role,))  # @30
            jobs.append(job)  # @- 保存工作线程，以便稍后等待完成。
            job.start()  # @- 启动当前角色的线程。
        for job in jobs:  # @32
            job.join()  # @33
        out = []  # @35
        for i in range(0, size):  # @36
            out.append(log[i])  # @37
        return ''.join(out)  # @39
# %%
def solve(data, s):
    n=data.range(data.num(),1,20)
    return s.zeroEvenOdd(n)
