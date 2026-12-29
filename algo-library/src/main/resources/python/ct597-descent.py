class Solution:  # @4 封装本题解法。
    def parseBoolExpr(self, s):  # @5
        pos = [0]  # @6
        result = self.visit(s, pos)  # @7
        return result  # @8

    def visit(self, s, pos):  # @11
        op = s[pos[0]]  # @12
        pos[0] += 1  # @13
        if op in 'tf':  # @14
            return op == 't'  # @15
        pos[0] += 1  # @17
        value = self.visit(s, pos)  # @18
        while s[pos[0]] == ',':  # @19
            pos[0] += 1  # @20
            arg = self.visit(s, pos)  # @21
            value = (value and arg) if op == '&' else (value or arg)  # @22
        pos[0] += 1  # @24
        return not value if op == '!' else value  # @25
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=80,"表达式长度 1 至 80。")
    ops=[]
    need=True
    i=0
    while i<len(a):
        c=a[i]
        if need:
            if c in "tf":
                need=False
            else:
                i+=1
                data.check(c in "!&|" and i<len(a) and a[i]=="(", "需要常量或运算符与左括号。")
                ops.append(c)
        else:
            data.check(bool(ops),"多余的符号。")
            if c==")":
                ops.pop()
            else:
                data.check(c=="," and ops[-1]!="!", "参数或分隔符有误。")
                need=True
        i+=1
    data.check(not need and not ops,"表达式未完成。")
    return s.parseBoolExpr(a)
