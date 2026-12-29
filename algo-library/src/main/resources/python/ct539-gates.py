import threading  # @- 使用真实工作线程和同步原语。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def fooBar(self, n: int) -> str:  # @5
        size = 2 * n  # @6
        owner = [0] * (size)  # @7
        for i in range(0, size):  # @8
            owner[i] = i % 2  # @9
        log = []  # @11
        gates = [threading.Semaphore(0) for _ in range(2)]  # @12,13
        gates[owner[0]].release()  # @14
        jobs = []  # @15
        for r in range(0, 2):  # @16
            role = r  # @17
            def work(role):  # @18
                for i in range(0, size):  # @19
                    if owner[i] != role:  # @20
                        continue  # @21
                    gates[role].acquire()  # @23
                    token = "foo" if role == 0 else "bar"  # @24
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
    return s.fooBar(data.range(data.num(), 1, 16))
