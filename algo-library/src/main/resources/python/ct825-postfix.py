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
        post = []  # @33
        ops = []  # @34
        for token in tokens:  # @35
            ch = token[0]  # @36
            if ch >= '0':  # @37
                post.append(token)  # @38
            else:  # @39
                if ch == '(':  # @40
                    ops.append(token)  # @41
                else:  # @42
                    while ops:  # @43
                        top = ops[-1][0]  # @44
                        if top == '(' or (ch == '*' and top != '*'):  # @45
                            break  # @46
                        post.append(ops.pop())  # @48
                    if ch == ')':  # @50
                        ops.pop()  # @51
                    else:  # @52
                        ops.append(token)  # @53
        while ops:  # @58
            post.append(ops.pop())  # @59
        stack = []  # @61
        for token in post:  # @62
            ch = token[0]  # @63
            poly = {}  # @64
            if ch >= '0':  # @65
                key = ""  # @66
                coefficient = 1  # @67
                if ch >= 'a':  # @68
                    if token in assigned:  # @69
                        coefficient = assigned[token]  # @70
                    else:  # @71
                        key = "*" + token  # @72
                else:  # @74
                    coefficient = int(token)  # @75
                poly[key] = coefficient  # @77
            else:  # @78
                b = stack.pop()  # @79
                a = stack.pop()  # @80
                if ch == '*':  # @81
                    for x in sorted(a):  # @82
                        for y in sorted(b):  # @83
                            raw = x + y  # @84
                            factors = []  # @85
                            pos = 0  # @86
                            while pos < len(raw):  # @87
                                pos += 1  # @88
                                begin = pos  # @89
                                while pos < len(raw) and raw[pos] != '*':  # @90
                                    pos += 1  # @91
                                factors.append(raw[begin:pos])  # @93
                            factors.sort()  # @95
                            canonical = ""  # @96
                            for name in factors:  # @97
                                canonical += "*" + name  # @98
                            delta = a[x] * b[y]  # @100
                            poly[canonical] = poly.get(canonical, 0) + delta  # @101
                else:  # @104
                    poly.update(a)  # @105
                    for key in sorted(b):  # @106
                        delta = b[key] if ch == '+' else -b[key]  # @107
                        poly[key] = poly.get(key, 0) + delta  # @108
            stack.append(poly)  # @112
        result = stack[-1]  # @114
        answer = []  # @115
        maxDegree = 0  # @116
        degrees = {}  # @117
        for key in sorted(result):  # @118
            d = 0  # @119
            for j in range(0, len(key)):  # @120
                if key[j] == '*':  # @121
                    d += 1  # @122
            degrees[key] = d  # @125
            maxDegree = max(maxDegree, d)  # @126
        for d in range(maxDegree, 0 - 1, -1):  # @128
            for key in sorted(result):  # @129
                coefficient = result[key]  # @130
                if degrees[key] == d and coefficient != 0:  # @131
                    answer.append(str(coefficient) + key)  # @132
        return answer  # @136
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
