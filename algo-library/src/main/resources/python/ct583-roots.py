class Solution:  # @4 封装解法，每次处理一组独立输入。
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:  # @5
        n = len(accounts)  # @6
        group = [0] * (n)  # @7
        parent = [0] * (n)  # @8
        for i in range(0, n):  # @9
            parent[i] = i  # @10
        first = {}  # @12
        for i in range(0, n):  # @13
            size = len(accounts[i])  # @14
            for j in range(1, size):  # @15
                email = accounts[i][j]  # @16
                if email not in first:  # @17
                    first[email] = i  # @18
                    continue  # @19
                other = first[email]  # @21
                a = i  # @22
                while parent[a] != a:  # @23
                    a = parent[a]  # @24
                b = other  # @26
                while parent[b] != b:  # @27
                    b = parent[b]  # @28
                parent[max(a, b)] = min(a, b)  # @30
        for i in range(0, n):  # @33
            r = i  # @34
            while r != parent[r]:  # @35
                r = parent[r]  # @36
            group[i] = r  # @38
        out = []  # @40
        for r in range(0, n):  # @41
            if group[r] == r:  # @42
                emails = set()  # @43
                for i in range(0, n):  # @44
                    if group[i] == r:  # @45
                        width = len(accounts[i])  # @46
                        for j in range(1, width):  # @47
                            emails.add(accounts[i][j])  # @48
                row = []  # @52
                row.append(accounts[r][0])  # @53
                row.extend(sorted(emails))  # @54
                out.append(row)  # @55
        return out  # @58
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
