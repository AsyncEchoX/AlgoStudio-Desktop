import threading  # @- 使用独立线程和同步原语。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def printInOrder(self, order: list[int]) -> str:  # @5
        n = len(order)  # @6
        words = ["first","second","third"]  # @7
        log = []  # @8
        lock = threading.RLock()  # @9
        ready = threading.Condition(lock)  # @10
        turn = [0]  # @11
        jobs = []  # @12
        for i in range(0, n):  # @13
            role = order[i] - 1  # @14
            def work(role):  # @15
                ready.acquire()  # @16
                while turn[0] != role:  # @17
                    ready.wait()  # @18
                log.append(words[role])  # @20
                turn[0] += 1  # @21
                ready.notify_all()  # @22
                ready.release()  # @23
            job = threading.Thread(target=work, args=(role,))  # @24
            jobs.append(job)  # @- 保存当前线程。
            job.start()  # @- 启动当前角色。
        for job in jobs:  # @26
            job.join()  # @27
        out = ""  # @29
        for i in range(0, n):  # @30
            out += log[i]  # @31
        return out  # @33
# %%
def solve(data, s):
    a=data.ints()
    data.check(sorted(a)==[1,2,3],"需要线程排列。")
    return s.printInOrder(a)
