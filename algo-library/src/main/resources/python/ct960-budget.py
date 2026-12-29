class Solution:  # @4 封装本题解法。
    def countRoutes(self, locations: list[int], start: int, finish: int, fuel: int) -> int:  # @5
        n = len(locations)  # @6
        mod = 1000000007  # @7
        distance = abs(locations[finish] - locations[start])  # @8
        if distance > fuel:  # @9
            return 0  # @10
        sign = 1 if locations[finish] >= locations[start] else -1  # @12
        source = sign * locations[start]  # @13
        goal = sign * locations[finish]  # @14
        x = [0] * (n)  # @15
        for i in range(0, n):  # @16
            x[i] = sign * locations[i]  # @17
        x.sort()  # @19
        budget = (fuel - distance) // 2  # @20
        diag = {}  # @21
        answer = 0  # @22
        for b in range(0, budget + 1):  # @23
            right = 0  # @24
            for i in range(n - 1, 0 - 1, -1):  # @25
                key = b - x[i]  # @26
                left = diag.get(key, 0)  # @27
                stop = 1 if x[i] == goal else 0  # @28
                ways = (left + right + stop) % mod  # @29
                if x[i] == source:  # @30
                    answer = ways  # @31
                diag[key] = (left + ways) % mod  # @33
                right = (right + ways) % mod  # @34
        return answer  # @37
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),2,20)
    for z in a:
        data.range(z,1,1000000000)
    b = data.range(data.num(),0,19)
    c = data.range(data.num(),0,19)
    d = data.range(data.num(),0,200)
    data.range(b,0,len(a)-1)
    data.range(c,0,len(a)-1)
    data.check(len(set(a))==len(a),"元素不能重复。")
    return s.countRoutes(a, b, c, d)
