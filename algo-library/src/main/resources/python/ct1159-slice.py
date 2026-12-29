class Solution:  # @4 封装解法，每次处理一组独立输入。
    def exclusiveTime(self, n: int, logs: list[str]) -> list[int]:  # @5
        t = len(logs)  # @6
        ans = [0] * (n)  # @7
        stack = []  # @8
        prev = 0  # @9
        for entry in logs:  # @10
            p = entry.split(":")  # @11
            id = int(p[0])  # @12
            time = int(p[2])  # @13
            if p[1] == "start":  # @14
                if stack:  # @15
                    parent = stack[-1]  # @16
                    ans[parent] += time - prev  # @17
                stack.append(id)  # @19
                prev = time  # @20
            else:  # @22
                ans[id] += time - prev + 1  # @23
                stack.pop()  # @24
                prev = time + 1  # @25
        return ans  # @28
# %%
def solve(data, s):
    n,logs=data.range(data.num(),1,16),data.words()
    data.check(len(logs) >= 2 and len(logs) <= 40,"日志数量无效。")
    stack,next_time,prev=[],0,-1
    for s0 in logs:
        data.check(re.fullmatch("[0-9]{1,2}:(start|end):[0-9]{1,10}",s0),"日志格式无效。")
        p=s0.split(":")
        id,time=data.range(int(p[0]),0,n-1),data.range(int(p[2]),next_time,1000000000)
        if p[1]=="start":
            data.check(prev<time,"同刻重复开始。")
            stack.append(id)
            next_time=prev=time
        else:
            data.check(stack and stack.pop()==id,"调用不匹配。")
            next_time=time+1
    data.check(not stack,"有调用尚未返回。")
    return s.exclusiveTime(n,logs)
