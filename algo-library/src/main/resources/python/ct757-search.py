class Solution:  # @4 封装本题解法。
    def maximizeSweetness(self, sweetness: list[int], k: int) -> int:  # @5
        n = len(sweetness)  # @6
        groups = k + 1  # @7
        all = 0  # @8
        for i in range(0, n):  # @9
            all += sweetness[i]  # @10
        low = 0  # @12
        high = all // groups  # @13
        while low < high:  # @14
            mid = (low + high + 1) // 2  # @15
            count = 0  # @16
            sum = 0  # @17
            for i in range(0, n):  # @18
                sum += sweetness[i]  # @19
                if sum >= mid:  # @20
                    count += 1  # @21
                    sum = 0  # @22
            if count >= groups:  # @25
                low = mid  # @26
            else:  # @27
                high = mid - 1  # @28
        return low  # @31
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,16)
    for z in a:
        data.range(z,1,100000)
    b = data.range(data.num(),0,15)
    data.range(b,0,len(a)-1)
    return s.maximizeSweetness(a, b)
