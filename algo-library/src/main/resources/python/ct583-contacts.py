from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:  # @5
        n = len(accounts)  # @6
        group = [0] * (n)  # @7
        adj = []  # @8
        for i in range(0, n):  # @9
            adj.append([])  # @10
            group[i] = -1  # @11
        first = {}  # @13
        for i in range(0, n):  # @14
            size = len(accounts[i])  # @15
            for j in range(1, size):  # @16
                email = accounts[i][j]  # @17
                if email not in first:  # @18
                    first[email] = i  # @19
                    continue  # @20
                other = first[email]  # @22
                adj[i].append(other)  # @23
                adj[other].append(i)  # @24
        q = deque()  # @27
        for root in range(0, n):  # @28
            if group[root] == -1:  # @29
                group[root] = root  # @30
                q.append(root)  # @31
                while q:  # @32
                    u = q.popleft()  # @33
                    for v in adj[u]:  # @34
                        if group[v] == -1:  # @35
                            group[v] = root  # @36
                            q.append(v)  # @37
        out = []  # @43
        for r in range(0, n):  # @44
            if group[r] == r:  # @45
                emails = set()  # @46
                for i in range(0, n):  # @47
                    if group[i] == r:  # @48
                        width = len(accounts[i])  # @49
                        for j in range(1, width):  # @50
                            emails.add(accounts[i][j])  # @51
                row = []  # @55
                row.append(accounts[r][0])  # @56
                row.extend(sorted(emails))  # @57
                out.append(row)  # @58
        return out  # @61
# %%
def solve(data, s):
    import re
    n = data.range(data.num(), 1, 12)
    accounts, owners = [], {}
    for i in range(n):
        row = data.words()
        data.check(2 <= len(row) <= 7 and re.fullmatch("[A-Za-z]{1,12}", row[0]), "检查姓名与邮箱数量。")
        for email in row[1:]:
            data.check(re.fullmatch("[a-z0-9]{1,8}@[a-z]{1,8}[.]com", email), "邮箱格式无效。")
            data.check(owners.setdefault(email, row[0]) == row[0], "同一邮箱的姓名应一致。")
        accounts.append(row)
    return s.accountsMerge(accounts)
