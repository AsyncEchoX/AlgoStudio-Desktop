class Solution:  # @4 封装本题解法。
    def parseBoolExpr(self, s):  # @5
        stack = []  # @6
        for c in s:  # @7
            if c == ',':  # @8
                continue  # @9
            if c != ')':  # @11
                stack.append(c)  # @12
                continue  # @13
            yes = no = False  # @15
            while stack[-1] != '(':  # @16
                v = stack.pop()  # @17
                yes |= v == 't'  # @18
                no |= v == 'f'  # @19
            stack.pop()  # @21
            op = stack.pop()  # @22
            value = no if op == '!' else not no if op == '&' else yes  # @23
            stack.append('t' if value else 'f')  # @24
        return stack[-1] == 't'  # @26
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
