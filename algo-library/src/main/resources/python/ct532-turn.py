import threading  # @- 使用真实工作线程和同步原语。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def fizzBuzz(self, n: int) -> str:  # @5
        size = n  # @6
        owner = [0] * (size)  # @7
        for i in range(0, size):  # @8
            x = i + 1  # @9
            owner[i] = int(x % 3 == 0) + 2 * int(x % 5 == 0)  # @10
        log = []  # @12
        lock = threading.RLock()  # @13
        ready = threading.Condition(lock)  # @14
        turn = [0]  # @15
        jobs = []  # @16
        for r in range(0, 4):  # @17
            role = r  # @18
            def work(role):  # @19
                for i in range(0, size):  # @20
                    if owner[i] != role:  # @21
                        continue  # @22
                    ready.acquire()  # @24
                    while turn[0] != i:  # @25
                        ready.wait()  # @26
                    token = (str(i + 1), "fizz", "buzz", "fizzbuzz")[role]  # @28
                    log.append(token)  # @29
                    turn[0] += 1  # @30
                    ready.notify_all()  # @31
                    ready.release()  # @32
            job = threading.Thread(target=work, args=(role,))  # @34
            jobs.append(job)  # @- 保存工作线程，以便稍后等待完成。
            job.start()  # @- 启动当前角色的线程。
        for job in jobs:  # @36
            job.join()  # @37
        out = []  # @39
        for i in range(0, size):  # @40
            if i > 0:  # @41
                out.append(' ')  # @42
            out.append(log[i])  # @44
        return ''.join(out)  # @46
# %%
def solve(data, s):
    return s.fizzBuzz(data.range(data.num(), 1, 32))
