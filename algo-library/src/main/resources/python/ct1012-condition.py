from collections import deque  # @- 引入支持首尾常数时间操作的队列。
import threading  # @- 为操作创建独立线程。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def replay(self, cap: int, ops: list[list[int]]) -> list[int]:  # @5
        n = len(ops)  # @6
        out = []  # @7
        values = [0] * (n)  # @8
        lock = threading.RLock()  # @9
        q = deque()  # @10
        ready = threading.Condition(lock)  # @11
        i = 0  # @12
        while i < n:  # @13
            size = len(q)  # @14
            type = ops[i][0]  # @15
            blocked = (type == 0 and size == cap) or (type == 1 and size == 0)  # @16
            count = 2 if blocked else 1  # @17
            jobs = []  # @18
            for j in range(0, count):  # @19
                index = i + j  # @20
                def work(index):  # @21
                    op = ops[index][0]  # @22
                    lock.acquire()  # @23
                    if op == 0:  # @24
                        while len(q) == cap:  # @25
                            ready.wait()  # @26
                        q.append(ops[index][1])  # @28
                        ready.notify_all()  # @29
                    if op == 1:  # @31
                        while not q:  # @32
                            ready.wait()  # @33
                        values[index] = q.popleft()  # @35
                        ready.notify_all()  # @36
                    if op == 2:  # @38
                        values[index] = len(q)  # @39
                    lock.release()  # @41
                job = threading.Thread(target=work, args=(index,))  # @42
                jobs.append(job)  # @- 保存线程引用。
                job.start()  # @- 启动该请求。
            for j in range(0, count):  # @44
                jobs[j].join()  # @45
            for j in range(0, count):  # @47
                pos = i + j  # @48
                if ops[pos][0] != 0:  # @49
                    out.append(values[pos])  # @50
            i += count  # @53
        return out  # @55
# %%
def solve(data, s):
    cap,a=data.range(data.num(),1,6),data.grid()
    data.check(len(a) <= 18 and (len(a) == 0 or len(a[0]) == 2),"每个操作需要两个整数，最多十八条。")
    size,pending=0,-1
    for t,x in a:
        data.check(0<=t<=2 and (t==0 or x==0),"操作格式无效。")
        if pending!=-1:
            data.check(t==1-pending,"阻塞操作后需要紧邻相反操作。")
            pending=-1
        elif (t==0 and size==cap) or (t==1 and size==0):pending=t
        elif t==0:size+=1
        elif t==1:size-=1
    data.check(pending == -1,"末尾操作会持续等待。")
    return s.replay(cap,a)
