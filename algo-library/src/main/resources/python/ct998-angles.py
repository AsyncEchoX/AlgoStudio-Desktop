class Solution:  # @4 封装本题解法。
    def angleClock(self,hour,minutes):  # @5
        h = (hour%12)*30+minutes*0.5  # @6
        m = minutes*6  # @7
        gap = abs(h-m)  # @8
        answer = min(gap,360-gap)  # @9
        return answer  # @10
# %%
def solve(data,s):
    return s.angleClock(data.range(data.num(),1,12),data.range(data.num(),0,59))
