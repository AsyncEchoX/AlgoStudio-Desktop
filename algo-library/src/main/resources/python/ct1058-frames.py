class Solution:  # @4 封装本题解法。
    def braceExpansionII(self, expression: str) -> list[str]:  # @5
        n = len(expression)  # @6
        sums = []  # @7
        terms = []  # @8
        for i in range(0, n + 1):  # @9
            sums.append(set())  # @10
            terms.append(set())  # @11
        depth = 0  # @13
        terms[0].add("")  # @14
        for i in range(0, n):  # @15
            ch = expression[i]  # @16
            if ch == '{':  # @17
                depth += 1  # @18
                sums[depth].clear()  # @19
                terms[depth].clear()  # @20
                terms[depth].add("")  # @21
            else:  # @22
                if ch == ',':  # @23
                    sums[depth].update(terms[depth])  # @24
                    terms[depth].clear()  # @25
                    terms[depth].add("")  # @26
                else:  # @27
                    factor = set()  # @28
                    if ch == '}':  # @29
                        factor.update(sums[depth])  # @30
                        factor.update(terms[depth])  # @31
                        depth -= 1  # @32
                    else:  # @33
                        factor.add(ch)  # @34
                    merged = set()  # @36
                    for left in sorted(terms[depth]):  # @37
                        for right in sorted(factor):  # @38
                            merged.add(left + right)  # @39
                    terms[depth] = merged  # @42
        result = terms[0]  # @46
        return sorted(result)  # @47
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
