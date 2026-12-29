class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findLongestSubarray(self, a: list[str]) -> list[str]:  # @5
        n = len(a)  # @6
        left = 0  # @7
        best = 0  # @8
        flag = [0] * (n)  # @9
        for i in range(0, n):  # @10
            ch = a[i][0]  # @11
            digit = ch >= '0' and ch <= '9'  # @12
            flag[i] = int(digit)  # @13
        width = n - n % 2  # @15
        while width > 0 and best == 0:  # @16
            count = 0  # @17
            for j in range(0, n):  # @18
                count += flag[j]  # @19
                if j >= width:  # @20
                    count -= flag[j - width]  # @21
                if j + 1 >= width and count * 2 == width:  # @23
                    left = j + 1 - width  # @24
                    best = width  # @25
                    break  # @26
            width -= 2  # @29
        return a[left:left + best]  # @31
# %%
def solve(data, s):
    a=data.words()
    data.check(len(a)<=32,"项目过多。")
    for t in a: data.check(re.fullmatch("[a-zA-Z]{1,12}|[0-9]{1,12}",t),"项目类型无效。")
    return s.findLongestSubarray(a)
