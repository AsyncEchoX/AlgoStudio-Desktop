class Solution:  # @4 封装本题解法。
    def braceExpansionII(self, expression: str) -> list[str]:  # @5
        n = len(expression)  # @6
        pending = []  # @7
        pending.append(expression)  # @8
        result = set()  # @9
        while pending:  # @10
            text = pending.pop()  # @11
            l = -1  # @12
            r = 0  # @13
            while r < len(text) and text[r] != '}':  # @14
                if text[r] == '{':  # @15
                    l = r  # @16
                r += 1  # @18
            if r == len(text):  # @20
                result.add(text)  # @21
            else:  # @22
                prefix = text[:l]  # @23
                suffix = text[r + 1:]  # @24
                start = l + 1  # @25
                for i in range(start, r + 1):  # @26
                    if i == r or text[i] == ',':  # @27
                        item = text[start:i]  # @28
                        pending.append(prefix + item + suffix)  # @29
                        start = i + 1  # @30
        return sorted(result)  # @35
# %%
def solve(data, s):
    text=data.line()
    data.check(re.fullmatch("[a-z{},]{1,40}",text),"请使用小写字母、逗号和花括号，长度不超过四十。")
    parts=[]
    ready=False
    count=0
    for ch in text:
        if ch=="{":
            parts.append(0)
            ready=False
        elif ch==",":
            count+=1
            data.check(parts and ready and count<=8,"逗号应位于括号内且不超过八个。")
            parts[-1]+=1
            ready=False
        elif ch=="}":
            data.check(parts and ready and parts[-1]>0,"每组应有至少两项。")
            parts.pop()
        else:
            ready=True
    data.check(ready and not parts,"请补全表达式。")
    return s.braceExpansionII(text)
