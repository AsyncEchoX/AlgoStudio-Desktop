class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findLongestSubarray(self, a: list[str]) -> list[str]:  # @5
        n = len(a)  # @6
        left = 0  # @7
        best = 0  # @8
        first = [0] * (2 * n + 1)  # @9
        first = [-1] * (2 * n + 1)  # @10
        key = n  # @11
        first[key] = 0  # @12
        for i in range(0, n):  # @13
            ch = a[i][0]  # @14
            digit = ch >= '0' and ch <= '9'  # @15
            key += -1 if digit else 1  # @16
            if first[key] < 0:  # @17
                first[key] = i + 1  # @18
            else:  # @20
                width = i + 1 - first[key]  # @21
                if width > best:  # @22
                    left = first[key]  # @23
                    best = width  # @24
        return a[left:left + best]  # @28
# %%
def solve(data, s):
    a=data.words()
    data.check(len(a)<=32,"项目过多。")
    for t in a: data.check(re.fullmatch("[a-zA-Z]{1,12}|[0-9]{1,12}",t),"项目类型无效。")
    return s.findLongestSubarray(a)
