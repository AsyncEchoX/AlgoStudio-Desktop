class Solution:  # @4 封装本题解法。
    def sortByBits(self, arr: list[int]) -> list[int]:  # @5
        n = len(arr)  # @6
        answer = [0] * (n)  # @7
        base = 10001  # @8
        for i in range(0, n):  # @9
            bits = arr[i].bit_count()  # @10
            answer[i] = bits * base + arr[i]  # @11
        answer.sort()  # @13
        for i in range(0, n):  # @14
            answer[i] %= base  # @15
        return answer  # @17
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,0,10000)
    return s.sortByBits(a)
