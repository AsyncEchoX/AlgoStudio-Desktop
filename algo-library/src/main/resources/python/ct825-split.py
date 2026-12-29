class Solution:  # @4 封装本题解法。
    def basicCalculatorIV(self, expression: str, evalvars: list[str], evalints: list[int]) -> list[str]:  # @5
        n = len(expression)  # @6
        assigned = {}  # @7
        for i in range(0, len(evalvars)):  # @8
            assigned[evalvars[i]] = evalints[i]  # @9
        tokens = []  # @11
        at = 0  # @12
        while at < n:  # @13
            first = at  # @14
            ch = expression[at]  # @15
            at += 1  # @16
            if ch != ' ':  # @17
                if ch >= 'a':  # @18
                    while at < n and expression[at] >= 'a':  # @19
                        at += 1  # @20
                else:  # @22
                    if ch >= '0' and ch <= '9':  # @23
                        while at < n and expression[at] >= '0' and expression[at] <= '9':  # @24
                            at += 1  # @25
                token = expression[first:at]  # @29
                tokens.append(token)  # @30
        size = len(tokens)  # @33
        lo = [0] * (size)  # @34
        hi = [0] * (size)  # @35
        cut = [0] * (size)  # @36
        child = [0] * (size)  # @37
        count = 1  # @38
        hi[0] = size - 1  # @39
        p = 0  # @40
        while p < count:  # @41
            l = lo[p]  # @42
            r = hi[p]  # @43
            split = -1  # @44
            level = 0  # @45
            for j in range(l, r + 1):  # @46
                ch = tokens[j][0]  # @47
                if ch == '(':  # @48
                    level += 1  # @49
                if ch == ')':  # @51
                    level -= 1  # @52
                if level == 0 and (ch == '+' or ch == '-' or ch == '*'):  # @54
                    if ch != '*' or split < 0 or tokens[split] == "*":  # @55
                        split = j  # @56
            if split >= 0:  # @60
                cut[p] = split  # @61
                child[p] = count  # @62
                lo[count] = l  # @63
                hi[count] = split - 1  # @64
                lo[count + 1] = split + 1  # @65
                hi[count + 1] = r  # @66
                count += 2  # @67
                p += 1  # @68
            else:  # @69
                if l == r:  # @70
                    cut[p] = -1  # @71
                    p += 1  # @72
                else:  # @73
                    lo[p] += 1  # @74
                    hi[p] -= 1  # @75
        names = []  # @79
        coeff = []  # @80
        for i in range(0, count):  # @81
            names.append([])  # @82
            coeff.append([])  # @83
        for id in range(count - 1, 0 - 1, -1):  # @85
            keys = names[id]  # @86
            vals = coeff[id]  # @87
            if cut[id] < 0:  # @88
                token = tokens[lo[id]]  # @89
                ch = token[0]  # @90
                key = ""  # @91
                coefficient = 1  # @92
                if ch >= 'a':  # @93
                    if token in assigned:  # @94
                        coefficient = assigned[token]  # @95
                    else:  # @96
                        key = "*" + token  # @97
                else:  # @99
                    coefficient = int(token)  # @100
                keys.append(key)  # @102
                vals.append(coefficient)  # @103
            else:  # @104
                a = child[id]  # @105
                b = a + 1  # @106
                op = tokens[cut[id]][0]  # @107
                if op == '*':  # @108
                    for i in range(len(names[a])):  # @109
                        for j in range(len(names[b])):  # @110
                            keys.append(names[a][i] + names[b][j])  # @111
                            vals.append(coeff[a][i] * coeff[b][j])  # @112
                else:  # @115
                    for u in range(a, b + 1):  # @116
                        sign = -1 if u == b and op == '-' else 1  # @117
                        for j in range(len(names[u])):  # @118
                            keys.append(names[u][j])  # @119
                            vals.append(sign * coeff[u][j])  # @120
            terms = len(keys)  # @125
        result = {}  # @127
        for i in range(len(names[0])):  # @128
            raw = names[0][i]  # @129
            factors = []  # @130
            pos = 0  # @131
            while pos < len(raw):  # @132
                pos += 1  # @133
                begin = pos  # @134
                while pos < len(raw) and raw[pos] != '*':  # @135
                    pos += 1  # @136
                factors.append(raw[begin:pos])  # @138
            factors.sort()  # @140
            canonical = ""  # @141
            for name in factors:  # @142
                canonical += "*" + name  # @143
            delta = coeff[0][i]  # @145
            result[canonical] = result.get(canonical, 0) + delta  # @146
        answer = []  # @148
        maxDegree = 0  # @149
        degrees = {}  # @150
        for key in sorted(result):  # @151
            d = 0  # @152
            for j in range(0, len(key)):  # @153
                if key[j] == '*':  # @154
                    d += 1  # @155
            degrees[key] = d  # @158
            maxDegree = max(maxDegree, d)  # @159
        for d in range(maxDegree, 0 - 1, -1):  # @161
            for key in sorted(result):  # @162
                coefficient = result[key]  # @163
                if degrees[key] == d and coefficient != 0:  # @164
                    answer.append(str(coefficient) + key)  # @165
        return answer  # @169
# %%
def solve(data, s):
    expr=data.line()
    names=data.words()
    vals=data.ints()
    data.range(len(expr),1,128)
    data.range(len(names),0,100)
    data.check(len(names)==len(vals),"赋值需要一一对应。")
    assign={}
    for name,v in zip(names,vals):
        data.check(1<=len(name)<=20 and all('a'<=x<='z' for x in name) and name not in assign,"请检查变量名及重复赋值。")
        assign[name]=data.range(v,-100,100)
    need=True
    depth=count=i=0
    bound=1
    while i<len(expr):
        ch=expr[i]
        i+=1
        if ch==' ':
            continue
        if ch=='(':
            data.check(need,"左括号前缺运算符。")
            depth+=1
        elif ch==')':
            data.check(not need and depth>0,"括号不匹配。")
            depth-=1
        elif ch in '+-*':
            data.check(not need,"缺少操作数。")
            need=True
        else:
            num='0'<=ch<='9'
            data.check(need and (num or 'a'<=ch<='z'),"无效操作数。")
            first=i-1
            while i<len(expr) and expr[i] in ('0123456789' if num else 'abcdefghijklmnopqrstuvwxyz'):
                i+=1
            token=expr[first:i]
            data.check(len(token)<=(9 if num else 20),"操作数过长。")
            v=int(token) if num else assign.get(token,1)
            count+=1
            bound*=max(2,abs(v))
            data.check(count<=16 and bound<=10**18,"演示规模过大。")
            need=False
    data.check(not need and depth==0,"表达式不完整。")
    return s.basicCalculatorIV(expr,names,vals)
