class Solution:  # @4 封装本题解法。
    def minimumSwap(self,a,b):  # @5
        n=len(a)  # @6
        top=list(a)  # @7
        bottom=list(b)  # @8
        moves=0  # @9
        for i in range(n):  # @10
            if top[i]!=bottom[i]:  # @11
                mate=-1  # @12
                for j in range(i+1,n):  # @13
                    if top[j]!=bottom[j]:  # @14
                        mate=j  # @15
                        if top[j]==top[i]:  # @16
                            break  # @17
                if mate<0:  # @21
                    return -1  # @22
                if top[i]!=top[mate]:  # @24
                    tmp=top[i]  # @25
                    top[i]=bottom[i]  # @26
                    bottom[i]=tmp  # @27
                    moves+=1  # @28
                saved=top[i]  # @30
                top[i]=bottom[mate]  # @31
                bottom[mate]=saved  # @32
                moves+=1  # @33
        return moves  # @36
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all(x in "xy" for x in a),"请输入 1 至 40 个字符，字符集为 xy。")
    b=data.line()
    data.check(1<=len(b)<=40 and all(x in "xy" for x in b),"请输入 1 至 40 个字符，字符集为 xy。")
    data.check(len(a)==len(b),"两行长度应相等。")
    return s.minimumSwap(a,b)
