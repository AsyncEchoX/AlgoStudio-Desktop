class Solution:  # @4 封装本题解法。
    def simulate(self,ops):  # @5
        cap = len(ops)+1  # @6
        prev = [0]*cap  # @7
        next = [0]*cap  # @8
        count = {}  # @9
        out = []  # @10
        buckets=[]  # @11
        for i in range(cap):  # @12
            buckets.append([])  # @13
        pos={}  # @15
        for op in ops:  # @16
            if op in ("min","max"):  # @17
                f = next[0] if op=="min" else prev[0]  # @18
                answer="" if f==0 else buckets[f][0]  # @19
                out.append(answer)  # @20
            else:  # @21
                key=op[1:]  # @22
                old=count.get(key,0)  # @23
                f=old+(1 if op[0]=="+" else -1)  # @24
                if f>0 and not buckets[f]:  # @25
                    l = old if f>old else prev[old]  # @26
                    r=next[l]  # @27
                    prev[f]=l  # @28
                    next[f]=r  # @29
                    next[l]=f  # @30
                    prev[r]=f  # @31
                if old>0:  # @33
                    row=buckets[old]  # @34
                    i=pos[key]  # @35
                    last=row[-1]  # @36
                    row[i]=last  # @37
                    pos[last]=i  # @38
                    row.pop()  # @39
                    del pos[key]  # @40
                    if not row:  # @41
                        next[prev[old]]=next[old]  # @42
                        prev[next[old]]=prev[old]  # @43
                if f>0:  # @46
                    count[key]=f  # @47
                    pos[key]=len(buckets[f])  # @48
                    buckets[f].append(key)  # @49
                else:  # @50
                    del count[key]  # @51
        return out  # @55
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
