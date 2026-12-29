class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxNumberOfFamilies(self, n: int, seats: list[list[int]]) -> int:  # @5
        m = len(seats)  # @6
        blocked = {}  # @7
        order = []  # @8
        for p in seats:  # @9
            row = p[0]  # @10
            bit = 1 << (p[1] - 1)  # @11
            if row not in blocked:  # @12
                order.append(row)  # @13
            blocked[row] = blocked.get(row, 0) | bit  # @15
        ans = 2 * (n - len(blocked))  # @17
        for row in order:  # @18
            mask = blocked[row]  # @19
            left = (mask & 30) == 0  # @20
            mid = (mask & 120) == 0  # @21
            right = (mask & 480) == 0  # @22
            if left and right:  # @23
                ans += 2  # @24
            else:  # @26
                if left or mid or right:  # @27
                    ans += 1  # @28
        return ans  # @32
# %%
def solve(data, s):
    n=data.range(data.num(),1,1000000000)
    a=data.grid()
    data.check(len(a)>=0 and len(a)<=32 and (len(a)==0 or len(a[0])==2),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,1,1000000000)
    seen=set()
    for x,y in a:
        data.check(x<=n and y<=10 and (x,y) not in seen,"座位无效或重复。")
        seen.add((x,y))
    return s.maxNumberOfFamilies(n,a)
