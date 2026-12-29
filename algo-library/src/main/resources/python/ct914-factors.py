class Solution:  # @4 封装本题解法。
    def isGoodArray(self, nums: list[int]) -> bool:  # @5
        n = len(nums)  # @6
        rest = nums[0]  # @7
        d = 2  # @8
        while rest > 1:  # @9
            if d > rest // d:  # @10
                d = rest  # @11
            if rest % d == 0:  # @13
                prime = d  # @14
                common = True  # @15
                for i in range(1, n):  # @16
                    if nums[i] % prime != 0:  # @17
                        common = False  # @18
                        break  # @19
                if common:  # @22
                    return False  # @23
                while rest % prime == 0:  # @25
                    rest //= prime  # @26
            d += 1  # @29
        return True  # @31
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,1,1000000000)
    return s.isGoodArray(a)
