class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxNumberOfFamilies(self, n: int, seats: list[list[int]]) -> int:  # @5
        m = len(seats)  # @6
        seats.sort()  # @7
        ans = 2 * n  # @8
        i = 0  # @9
        while i < m:  # @10
            row = seats[i][0]  # @11
            left = True  # @12
            mid = True  # @13
            right = True  # @14
            while i < m and seats[i][0] == row:  # @15
                x = seats[i][1]  # @16
                if x >= 2 and x <= 5:  # @17
                    left = False  # @18
                if x >= 4 and x <= 7:  # @20
                    mid = False  # @21
                if x >= 6 and x <= 9:  # @23
                    right = False  # @24
                i += 1  # @26
            if left == False or right == False:  # @28
                ans -= 1  # @29
                if left == False and mid == False and right == False:  # @30
                    ans -= 1  # @31
        return ans  # @35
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
