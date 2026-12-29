import threading  # @- 使用真实工作线程和同步原语。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def fooBar(self, n: int) -> str:  # @5
        size = 2 * n  # @6
        owner = [0] * (size)  # @7
        for i in range(0, size):  # @8
            owner[i] = i % 2  # @9
        log = []  # @11
        lock = threading.RLock()  # @12
        ready = threading.Condition(lock)  # @13
        turn = [0]  # @14
        jobs = []  # @15
        for r in range(0, 2):  # @16
            role = r  # @17
            def work(role):  # @18
                for i in range(0, size):  # @19
                    if owner[i] != role:  # @20
                        continue  # @21
                    ready.acquire()  # @23
                    while turn[0] != i:  # @24
                        ready.wait()  # @25
                    token = "foo" if role == 0 else "bar"  # @27
                    log.append(token)  # @28
                    turn[0] += 1  # @29
                    ready.notify_all()  # @30
                    ready.release()  # @31
            job = threading.Thread(target=work, args=(role,))  # @33
            jobs.append(job)  # @- 保存工作线程，以便稍后等待完成。
            job.start()  # @- 启动当前角色的线程。
        for job in jobs:  # @35
            job.join()  # @36
        out = []  # @38
        for i in range(0, size):  # @39
            out.append(log[i])  # @40
        return ''.join(out)  # @42
# %%
def solve(data, s):
    return s.fooBar(data.range(data.num(), 1, 16))
