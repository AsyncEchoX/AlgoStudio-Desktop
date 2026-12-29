class Solution:  # @4 封装解法，每次处理一组独立输入。
    def browserHistory(self, home: str, ops: list[str], args: list[str]) -> list[str]:  # @5
        n = len(ops)  # @6
        out = []  # @7
        past = []  # @8
        future = []  # @9
        current = home  # @10
        for i in range(0, n):  # @11
            if ops[i] == "visit":  # @12
                past.append(current)  # @13
                future.clear()  # @14
                current = args[i]  # @15
            else:  # @17
                steps = int(args[i])  # @18
                if ops[i] == "back":  # @19
                    while steps > 0 and past:  # @20
                        future.append(current)  # @21
                        current = past.pop()  # @22
                        steps -= 1  # @23
                else:  # @26
                    while steps > 0 and future:  # @27
                        past.append(current)  # @28
                        current = future.pop()  # @29
                        steps -= 1  # @30
                out.append(current)  # @33
        return out  # @36
# %%
def solve(data, s):
    h,op,args=data.line(),data.words(),data.words()
    data.check(len(op) == len(args) and len(op) <= 28,"操作数量或参数数量无效。")
    data.check(re.fullmatch("[a-zA-Z0-9./-]{1,32}",h),"首页名无效。")
    for x,y in zip(op,args):
        data.check(re.fullmatch("[a-zA-Z0-9./-]{1,32}",y) if x=="visit" else x in ("back","forward") and re.fullmatch("[1-9][0-9]{0,5}|1000000",y),"操作或参数无效。")
    return s.browserHistory(h,op,args)
