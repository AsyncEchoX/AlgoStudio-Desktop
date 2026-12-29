class Solution:  # @4 封装本题解法。
    def numUniqueEmails(self,emails):  # @5
        keys=[]  # @6
        for mail in emails:  # @7
            at=mail.index('@')  # @8
            plus=mail.find('+')  # @9
            stop=at if plus<0 else plus  # @10
            local=mail[:stop].replace(".","")  # @11
            keys.append(local+mail[at:])  # @12
        keys.sort()  # @14
        count=0  # @15
        for i in range(len(keys)):  # @16
            if i==0 or keys[i]!=keys[i-1]:  # @17
                count+=1  # @18
        return count  # @21
# %%
def solve(data,s):
    emails=data.words()
    data.check(1<=len(emails)<=40,"请输入一至四十项。")
    for item in emails:
        local,sep,domain=item.partition("@")
        data.check(len(item)<=100 and item.isascii() and local and local[0].isalpha() and all("a"<=x<="z" or x in "+." for x in local) and local.lower()==local and domain.endswith(".com") and all(s.isalpha() and s.islower() for s in domain.split(".")),"请按邮件格式输入小写地址，域名以 .com 结尾。")
    return s.numUniqueEmails(emails)
