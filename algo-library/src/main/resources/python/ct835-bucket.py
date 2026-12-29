class Solution:  # @4 封装本题解法。
    def sortByBits(self, arr: list[int]) -> list[int]:  # @5
        n = len(arr)  # @6
        answer = [0] * (n)  # @7
        buckets = []  # @8
        for b in range(0, 14 + 1):  # @9
            buckets.append([])  # @10
        for i in range(0, n):  # @12
            x = arr[i]  # @13
            bits = 0  # @14
            while x > 0:  # @15
                x &= x - 1  # @16
                bits += 1  # @17
            bucket = buckets[bits]  # @19
            pos = len(bucket)  # @20
            while pos > 0 and bucket[pos - 1] > arr[i]:  # @21
                pos -= 1  # @22
            bucket.insert(pos, arr[i])  # @24
        pos = 0  # @26
        for bucket in buckets:  # @27
            for value in bucket:  # @28
                answer[pos] = value  # @29
                pos += 1  # @30
        return answer  # @33
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,0,10000)
    return s.sortByBits(a)
