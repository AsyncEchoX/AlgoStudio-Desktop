class Solution:  # @4 封装解法，每次处理一组独立输入。
    def nearestPalindromic(self, text: str) -> str:  # @5
        value = int(text)  # @6
        low = 1  # @7
        high = value  # @8
        selfCount = int(text == text[::-1])  # @9
        while low < high:  # @10
            mid = (low + high) // 2  # @11
            count = -selfCount  # @12
            for side in range(0, 2):  # @13
                bound = value + mid if side == 0 else value - mid - 1  # @14
                s = str(bound)  # @15
                n = len(s)  # @16
                k = n // 2  # @17
                left = s[:n-k]  # @18
                tail = s[:k][::-1]  # @19
                power = 1  # @20
                for i in range(0, k):  # @21
                    power *= 10  # @22
                total = int(left) + power - 1  # @24
                if int(left+tail) <= bound:  # @25
                    total += 1  # @26
                count += total if side == 0 else -total  # @28
            if count > 0:  # @30
                high = mid  # @31
            else:  # @33
                low = mid + 1  # @34
        smaller = str(value - low)  # @37
        if smaller == smaller[::-1]:  # @38
            return smaller  # @39
        return str(value+low)  # @41
# %%
def solve(data, s):
    t=data.line()
    data.check(re.fullmatch("[1-9][0-9]{0,17}",t),"需要至多十八位的正整数。")
    return s.nearestPalindromic(t)
