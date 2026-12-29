class Solution:  # @4 封装解法，每次处理一组独立输入。
    def browserHistory(self, home: str, ops: list[str], args: list[str]) -> list[str]:  # @5
        n = len(ops)  # @6
        out = []  # @7
        pages = [""] * (n + 1)  # @8
        pages[0] = home  # @9
        pos = 0  # @10
        last = 0  # @11
        for i in range(0, n):  # @12
            if ops[i] == "visit":  # @13
                pos += 1  # @14
                pages[pos] = args[i]  # @15
                last = pos  # @16
            else:  # @18
                steps = int(args[i])  # @19
                if ops[i] == "back":  # @20
                    pos = max(0, pos - steps)  # @21
                else:  # @23
                    pos = min(last, pos + steps)  # @24
                out.append(pages[pos])  # @26
        return out  # @29
# %%
def solve(data, s):
    h,op,args=data.line(),data.words(),data.words()
    data.check(len(op) == len(args) and len(op) <= 28,"操作数量或参数数量无效。")
    data.check(re.fullmatch("[a-zA-Z0-9./-]{1,32}",h),"首页名无效。")
    for x,y in zip(op,args):
        data.check(re.fullmatch("[a-zA-Z0-9./-]{1,32}",y) if x=="visit" else x in ("back","forward") and re.fullmatch("[1-9][0-9]{0,5}|1000000",y),"操作或参数无效。")
    return s.browserHistory(h,op,args)
