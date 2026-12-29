class Solution:  # @4 封装解法，每次处理一组独立输入。
    def deleteDuplicateEmails(self, ids: list[int], mail: list[str]) -> list[str]:  # @5
        n = len(ids)  # @6
        order = [0] * n  # @7
        for i in range(0, n):  # @8
            order[i] = i  # @9
        order.sort(key=lambda i: ids[i])  # @11
        out = []  # @12
        for i in order:  # @13
            drop = False  # @14
            for j in range(0, n):  # @15
                if ids[j] < ids[i] and mail[j] == mail[i]:  # @16
                    drop = True  # @17
                    break  # @18
            if not drop:  # @21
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
