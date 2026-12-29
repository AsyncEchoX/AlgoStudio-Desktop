import threading  # @- 为操作创建独立线程。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def replay(self, cap: int, ops: list[list[int]]) -> list[int]:  # @5
        n = len(ops)  # @6
        out = []  # @7
        values = [0] * (n)  # @8
        lock = threading.RLock()  # @9
        buf = [0] * (cap)  # @10
        state = [0] * (3)  # @11
        slots = threading.Semaphore(cap)  # @12
        items = threading.Semaphore(0)  # @13
        i = 0  # @14
        while i < n:  # @15
            size = state[2]  # @16
            type = ops[i][0]  # @17
            blocked = (type == 0 and size == cap) or (type == 1 and size == 0)  # @18
            count = 2 if blocked else 1  # @19
            jobs = []  # @20
            for j in range(0, count):  # @21
                index = i + j  # @22
                def work(index):  # @23
                    op = ops[index][0]  # @24
                    if op == 0:  # @25
                        slots.acquire()  # @26
                    if op == 1:  # @28
                        items.acquire()  # @29
                    lock.acquire()  # @31
                    if op == 0:  # @32
                        buf[state[1]] = ops[index][1]  # @33
                        state[1] = (state[1] + 1) % cap  # @34
                        state[2] += 1  # @35
                    if op == 1:  # @37
                        values[index] = buf[state[0]]  # @38
                        state[0] = (state[0] + 1) % cap  # @39
                        state[2] -= 1  # @40
                    if op == 2:  # @42
                        values[index] = state[2]  # @43
                    lock.release()  # @45
                    if op == 0:  # @46
                        items.release()  # @47
                    if op == 1:  # @49
                        slots.release()  # @50
                job = threading.Thread(target=work, args=(index,))  # @52
                jobs.append(job)  # @- 保存线程引用。
                job.start()  # @- 启动该请求。
            for j in range(0, count):  # @54
                jobs[j].join()  # @55
            for j in range(0, count):  # @57
                pos = i + j  # @58
                if ops[pos][0] != 0:  # @59
                    out.append(values[pos])  # @60
            i += count  # @63
        return out  # @65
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
