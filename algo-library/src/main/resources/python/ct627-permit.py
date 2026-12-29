import threading  # @- 使用独立线程和同步原语。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def printInOrder(self, order: list[int]) -> str:  # @5
        n = len(order)  # @6
        words = ["first","second","third"]  # @7
        log = []  # @8
        gates = [threading.Semaphore(0) for _ in range(3)]  # @9
        gates[0].release()  # @11
        jobs = []  # @12
        for i in range(0, n):  # @13
            role = order[i] - 1  # @14
            def work(role):  # @15
                gates[role].acquire()  # @16
                log.append(words[role])  # @17
                if role + 1 < n:  # @18
                    gates[role + 1].release()  # @19
            job = threading.Thread(target=work, args=(role,))  # @21
            jobs.append(job)  # @- 保存当前线程。
            job.start()  # @- 启动当前角色。
        for job in jobs:  # @23
            job.join()  # @24
        out = ""  # @26
        for i in range(0, n):  # @27
            out += log[i]  # @28
        return out  # @30
# %%
def solve(data, s):
    a=data.ints()
    data.check(sorted(a)==[1,2,3],"需要线程排列。")
    return s.printInOrder(a)
