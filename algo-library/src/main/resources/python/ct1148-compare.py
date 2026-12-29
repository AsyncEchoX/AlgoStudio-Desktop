class Solution:  # @4 封装本题解法。
    def findDuplicate(self,paths):  # @5
        out=[]  # @6
        names=[]  # @7
        texts=[]  # @8
        for line in paths:  # @9
            cols=line.split(" ")  # @10
            for i in range(1,len(cols)):  # @11
                token=cols[i]  # @12
                cut=token.index('(')  # @13
                names.append(cols[0]+"/"+token[:cut])  # @14
                texts.append(token[cut+1:-1])  # @15
        n=len(names)  # @18
        used=[False]*n  # @19
        for i in range(n):  # @20
            if not used[i]:  # @21
                row=[]  # @22
                for j in range(i,n):  # @23
                    if not used[j] and texts[i]==texts[j]:  # @24
                        used[j]=True  # @25
                        row.append(names[j])  # @26
                if len(row)>1:  # @29
                    out.append(row)  # @30
        return out  # @34
# %%
def solve(data,s):
    raw=data.line()
    paths=raw.split(";")
    data.check(len(raw)<=500 and len(paths)<=16,"输入至多五百字符和十六个目录描述。")
    seen=set()
    for line in paths:
        cols=line.split(" ")
        data.check(len(cols)>=2 and all(w.isascii() and w.isalnum() for w in cols[0].split("/")),"请检查目录描述。")
        for v in cols[1:]:
            name,sep,content=v.partition("(")
            key,ext,typ=name.partition(".")
            data.check(sep and ext and content.endswith(")") and all(w.isascii() and w.isalnum() for w in (key,typ,content[:-1])),"请检查文件描述。")
            full=cols[0]+"/"+name
            data.check(full not in seen and len(seen)<32,"至多三十二个文件，完整路径不能重复。")
            seen.add(full)
    return s.findDuplicate(paths)
