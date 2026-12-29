class Solution:  # @4 封装本题解法。
    def isStrobogrammatic(self, num: str) -> bool:  # @5
        n = len(num)  # @6
        left = 0  # @7
        right = n - 1  # @8
        while left <= right:  # @9
            x = num[left]  # @10
            y = num[right]  # @11
            same = x == y and (x == '0' or x == '1' or x == '8')  # @12
            swap = (x == '6' and y == '9') or (x == '9' and y == '6')  # @13
            if not same and not swap:  # @14
                return False  # @15
            left += 1  # @17
            right -= 1  # @18
        return True  # @20
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,50)
    data.check(all(ch in "0123456789" for ch in a),"请检查字符串字符。")
    data.check(len(a)==1 or a[0]!="0","不能有前导零。")
    return s.isStrobogrammatic(a)
