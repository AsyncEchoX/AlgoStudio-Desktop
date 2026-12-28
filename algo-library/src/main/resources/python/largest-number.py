class Solution:  # @4 把解法和辅助方法放在同一类中。
    def largestNumber(self, nums: list[int]) -> str:  # @5
        n, width = len(nums), 0  # @6
        a = [None] * n  # @7
        for i in range(n):  # @8
            a[i] = str(nums[i])  # @9
            width = max(width, len(a[i]))  # @10
        for k in range(2 * width - 1, -1, -1):  # @12
            next = [0] * 10  # @13
            for s in a:  # @14
                d = ord(s[k % len(s)]) - ord('0')  # @15
                next[d] += 1  # @16
            offset = 0  # @18
            for d in range(9, -1, -1):  # @19
                count = next[d]  # @20
                next[d] = offset  # @21
                offset += count  # @22
            ordered = [None] * n  # @24
            for s in a:  # @25
                d = ord(s[k % len(s)]) - ord('0')  # @26
                ordered[next[d]] = s  # @27
                next[d] += 1  # @- 更新 next[d]，供下一步使用。
            a = ordered  # @29
        if a[0] == '0':  # @31
            return '0'  # @32
        out = []  # @34
        for s in a:  # @35
            out.append(s)  # @36
        return ''.join(out)  # @38
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) >= 1 and len(a) <= 100, '输入 1 到 100 个整数')
    for x in a:
        data.range(x, 0, 1000000000)
    return s.largestNumber(a)
