import threading  # @- 使用真实工作线程和同步原语。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def fizzBuzz(self, n: int) -> str:  # @5
        size = n  # @6
        owner = [0] * (size)  # @7
        for i in range(0, size):  # @8
            x = i + 1  # @9
            owner[i] = int(x % 3 == 0) + 2 * int(x % 5 == 0)  # @10
        log = []  # @12
        gates = [threading.Semaphore(0) for _ in range(4)]  # @13,14
        gates[owner[0]].release()  # @15
        jobs = []  # @16
        for r in range(0, 4):  # @17
            role = r  # @18
            def work(role):  # @19
                for i in range(0, size):  # @20
                    if owner[i] != role:  # @21
                        continue  # @22
                    gates[role].acquire()  # @24
                    token = (str(i + 1), "fizz", "buzz", "fizzbuzz")[role]  # @25
                    log.append(token)  # @26
                    if i + 1 < size:  # @27
                        gates[owner[i + 1]].release()  # @28
            job = threading.Thread(target=work, args=(role,))  # @31
            jobs.append(job)  # @- 保存工作线程，以便稍后等待完成。
            job.start()  # @- 启动当前角色的线程。
        for job in jobs:  # @33
            job.join()  # @34
        out = []  # @36
        for i in range(0, size):  # @37
            if i > 0:  # @38
                out.append(' ')  # @39
            out.append(log[i])  # @41
        return ''.join(out)  # @43
# %%
def solve(data, s):
    return s.fizzBuzz(data.range(data.num(), 1, 32))
