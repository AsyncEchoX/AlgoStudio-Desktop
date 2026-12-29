class Solution:  # @4 封装本题解法。
    def reorderLogFiles(self,logs):  # @5
        n = len(logs)  # @6
        letters = []  # @7
        digits = []  # @8
        for line in logs:  # @9
            p = line.index(" ")  # @10
            body = line[p+1:]  # @11
            if body[0]<"a":  # @12
                digits.append(line)  # @13
            else:  # @14
                j = len(letters)  # @15
                while j>0:  # @16
                    prev = letters[j-1]  # @17
                    cut = prev.index(" ")  # @18
                    old = prev[cut+1:]  # @19
                    if old<body or (old==body and prev[:cut]<=line[:p]):  # @20
                        break  # @21
                    j -= 1  # @23
                letters.insert(j,line)  # @25
        letters.extend(digits)  # @28
        return letters  # @29
# %%
def solve(data,s):
    import re
    a=data.line().split(";")
    data.check(len(a)<=15,"课堂至多 15 条日志。")
    for x in a:
        data.check(len(x)<=64 and re.fullmatch("[a-z0-9]+( [a-z]+( [a-z]+)*| [0-9]+( [0-9]+)*)",x),"日志须含标识和同类正文，使用单个空格。")
    return s.reorderLogFiles(a)
