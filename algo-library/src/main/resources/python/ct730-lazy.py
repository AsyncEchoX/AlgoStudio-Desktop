class Solution:  # @4 封装解法，每次处理一组独立输入。
    def excel(self, h: int, w: int, commands: list[list[int]]) -> list[int]:  # @5
        n = h * w  # @6
        rules = [[] for _ in range(n)]  # @7
        out = []  # @8
        for cmd in commands:  # @9
            id = cmd[1]  # @10
            if cmd[0] != 1:  # @11
                rules[id] = cmd  # @12
            if cmd[0] != 0:  # @14
                value = [0] * (n)  # @15
                done = [0] * (n)  # @16
                cursor = [0] * (n)  # @17
                stack = []  # @18
                stack.append(id)  # @19
                while stack:  # @20
                    u = stack[-1]  # @21
                    if rules[u] and rules[u][0] == 2 and cursor[u]+2 < len(rules[u]):  # @22
                        v = rules[u][cursor[u] + 2]  # @23
                        if done[v] == 0:  # @24
                            stack.append(v)  # @25
                        else:  # @27
                            value[u] += value[v]  # @28
                            cursor[u] += 1  # @29
                    else:  # @32
                        if rules[u] and rules[u][0] == 0:  # @33
                            value[u] = rules[u][2]  # @34
                        done[u] = 1  # @36
                        stack.pop()  # @37
                out.append(value[id])  # @40
        return out  # @43
# %%
def solve(data,s):
    h,w,q = data.range(data.num(),1,3),data.range(data.num(),1,3),data.range(data.num(),1,10)
    cmds,dep = [],{}
    def cell(z):
        data.check(re.fullmatch("[A-C][1-3]",z) and ord(z[0])-65<w and ord(z[1])-49<h,"单元格无效。")
        return (ord(z[1])-49)*w+ord(z[0])-65
    for _ in range(q):
        p=data.words()
        data.check(len(p)>=2 and p[0] in ("set","get","sum"),"命令无效。")
        op,idx=("set","get","sum").index(p[0]),cell(p[1])
        row=[op,idx]
        if op==0:
            data.check(len(p)==3 and re.fullmatch("-?[0-9]{1,3}",p[2]),"常量无效。")
            row.append(data.range(int(p[2]),-100,100))
        elif op==1:
            data.check(len(p)==2,"查询格式无效。")
        else:
            data.check(3<=len(p)<=5,"求和格式无效。")
            for token in p[2:]:
                pair=token.split(":")
                data.check(len(pair)<=2,"区域无效。")
                a,b=cell(pair[0]),cell(pair[-1])
                data.check(a//w<=b//w and a%w<=b%w,"区域顺序无效。")
                row.extend(r*w+c for r in range(a//w,b//w+1) for c in range(a%w,b%w+1))
        cmds.append(row)
        if op!=1:
            dep[idx]=row[2:] if op==2 else []
        if op==2:
            seen,todo=set(),[idx]
            while todo:
                i=todo.pop()
                if i not in seen:
                    seen.add(i)
                    data.check(idx not in dep.get(i,[]),"不允许循环引用。")
                    todo.extend(dep.get(i,[]))
    return s.excel(h,w,cmds)
