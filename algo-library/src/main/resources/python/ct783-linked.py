class Solution:  # @4 封装本题解法。
    def simulate(self,ops):  # @5
        cap = len(ops)+1  # @6
        prev = [0]*cap  # @7
        next = [0]*cap  # @8
        count = {}  # @9
        out = []  # @10
        first = [""]*cap  # @11
        first = [""]*cap  # @12
        before={}  # @13
        after={}  # @14
        for op in ops:  # @15
            if op in ("min","max"):  # @16
                f = next[0] if op=="min" else prev[0]  # @17
                answer=first[f]  # @18
                out.append(answer)  # @19
            else:  # @20
                key=op[1:]  # @21
                old=count.get(key,0)  # @22
                f=old+(1 if op[0]=="+" else -1)  # @23
                if f>0 and not first[f]:  # @24
                    l = old if f>old else prev[old]  # @25
                    r=next[l]  # @26
                    prev[f]=l  # @27
                    next[f]=r  # @28
                    next[l]=f  # @29
                    prev[r]=f  # @30
                if old>0:  # @32
                    a=before.pop(key)  # @33
                    b=after.pop(key)  # @34
                    if not a:  # @35
                        first[old]=b  # @36
                    else:  # @37
                        after[a]=b  # @38
                    if b:  # @40
                        before[b]=a  # @41
                    if not first[old]:  # @43
                        next[prev[old]]=next[old]  # @44
                        prev[next[old]]=prev[old]  # @45
                if f>0:  # @48
                    count[key]=f  # @49
                    b=first[f]  # @50
                    if b:  # @51
                        before[b]=key  # @52
                    before[key]=""  # @54
                    after[key]=b  # @55
                    first[f]=key  # @56
                else:  # @57
                    del count[key]  # @58
        return out  # @62
# %%
def solve(data,s):
    ops=data.words()
    data.check(len(ops)<=60,"最多 60 个指令。")
    counts={}
    for op in ops:
        if op in ("min","max"):
            continue
        data.check(2<=len(op)<=11 and op[0] in "+-" and all("a"<=c<="z" for c in op[1:]),"键为 1 至 10 个小写字母。")
        key=op[1:]
        counts[key]=counts.get(key,0)+(1 if op[0]=="+" else -1)
        data.check(counts[key]>=0,"不能减少不存在的键。")
    return [v or "-" for v in s.simulate(ops)]
