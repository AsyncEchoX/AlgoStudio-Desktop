class Solution:  # @4 封装本题解法。
    def angleClock(self,hour,minutes):  # @5
        ticks = (hour%12)*60  # @6
        for i in range(minutes):  # @7
            ticks = (ticks+720-11)%720  # @8
        shorter = min(ticks,720-ticks)  # @10
        return shorter/2.0  # @11
# %%
def solve(data,s):
    return s.angleClock(data.range(data.num(),1,12),data.range(data.num(),0,59))
