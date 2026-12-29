class Solution:  # @4 封装解法，每次处理一组独立输入。
    def deleteDuplicateEmails(self, ids: list[int], mail: list[str]) -> list[str]:  # @5
        n = len(ids)  # @6
        low = {}  # @7
        for i in range(0, n):  # @8
            key = mail[i]  # @9
            if key not in low or ids[i] < low[key]:  # @10
                low[key] = ids[i]  # @11
        order = [0] * n  # @14
        for i in range(0, n):  # @15
            order[i] = i  # @16
        order.sort(key=lambda i: ids[i])  # @18
        out = []  # @19
        for i in order:  # @20
            if ids[i] == low[mail[i]]:  # @21
                row = str(ids[i]) + " " + mail[i]  # @22
                out.append(row)  # @23
        return out  # @26
# %%
def solve(data, s):
    ids,mail=data.ints(),data.words()
    data.check(len(ids) <= 32 and len(ids) == len(mail),"两列长度不一致或过长。")
    data.check(len(set(ids))==len(ids) and all(x>0 for x in ids),"编号需要为互异正整数。")
    for t in mail:data.check(len(t)<=64 and re.fullmatch("[a-z0-9._%+'-]+@[a-z0-9-]+([.][a-z0-9-]+)+",t),"邮箱格式无效。")
    return s.deleteDuplicateEmails(ids,mail)
