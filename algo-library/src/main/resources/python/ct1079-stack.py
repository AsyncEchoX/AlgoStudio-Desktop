class Solution:  # @4 封装本题解法。
    def maxChunksToSorted(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        stack = [0] * (n)  # @7
        top = 0  # @8
        for i in range(0, n):  # @9
            x = arr[i]  # @10
            high = x  # @11
            if top > 0 and stack[top - 1] > x:  # @12
                high = stack[top - 1]  # @13
                while top > 0 and stack[top - 1] > x:  # @14
                    top -= 1  # @15
            stack[top] = high  # @18
            top += 1  # @19
        return top  # @21
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,0,100000000)
    return s.maxChunksToSorted(a)
