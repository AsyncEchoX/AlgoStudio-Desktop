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
        index={}  # @19
        groups=[]  # @20
        for i in range(n):  # @21
            text=texts[i]  # @22
            if text not in index:  # @23
                index[text]=len(groups)  # @24
                groups.append([])  # @25
            k=index[text]  # @27
            groups[k].append(names[i])  # @28
        for group in groups:  # @30
            if len(group)>1:  # @31
                out.append(group)  # @32
        return out  # @35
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
