class Solution:  # @4 封装本题解法。
    def threeEqualParts(self, arr: list[int]) -> list[int]:  # @5
        n = len(arr)  # @6
        ans = [-1, -1]  # @7
        buf = []  # @8
        for i in range(0, n):  # @9
            buf.append(str(arr[i]))  # @10
        bits = "".join(buf)  # @12
        for i in range(0, n - 2):  # @13
            x = 0  # @14
            while x <= i and arr[x] == 0:  # @15
                x += 1  # @16
            a = bits[x:i + 1]  # @18
            for j in range(i + 2, n):  # @19
                y = i + 1  # @20
                z = j  # @21
                while y < j and arr[y] == 0:  # @22
                    y += 1  # @23
                while z < n and arr[z] == 0:  # @25
                    z += 1  # @26
                b = bits[y:j]  # @28
                c = bits[z:]  # @29
                if a == b and a == c:  # @30
                    ans[0] = i  # @31
                    ans[1] = j  # @32
                    return ans  # @33
        return ans  # @37
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),3,80)
    for z in a:
        data.range(z,0,1)
    return s.threeEqualParts(a)
