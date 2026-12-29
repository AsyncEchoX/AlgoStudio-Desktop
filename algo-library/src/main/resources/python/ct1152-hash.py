class Solution:  # @4 封装本题解法。
    def numUniqueEmails(self,emails):  # @5
        seen=set()  # @6
        for mail in emails:  # @7
            at=mail.index('@')  # @8
            local=[]  # @9
            for i in range(at):  # @10
                ch=mail[i]  # @11
                if ch=='+':  # @12
                    break  # @13
                if ch!='.':  # @15
                    local.append(ch)  # @16
            key="".join(local)+mail[at:]  # @19
            seen.add(key)  # @20
        return len(seen)  # @22
# %%
def solve(data,s):
    emails=data.words()
    data.check(1<=len(emails)<=40,"请输入一至四十项。")
    for item in emails:
        local,sep,domain=item.partition("@")
        data.check(len(item)<=100 and item.isascii() and local and local[0].isalpha() and all("a"<=x<="z" or x in "+." for x in local) and local.lower()==local and domain.endswith(".com") and all(s.isalpha() and s.islower() for s in domain.split(".")),"请按邮件格式输入小写地址，域名以 .com 结尾。")
    return s.numUniqueEmails(emails)
