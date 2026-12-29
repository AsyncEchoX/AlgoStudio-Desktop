class Solution:  # @4 封装本题解法。
    def videoStitching(self, clips: list[list[int]], time: int) -> int:  # @5
        inf = len(clips) + 1  # @6
        dp = [0] * (time + 1)  # @7
        for i in range(1, time + 1):  # @8
            dp[i] = inf  # @9
            for clip in clips:  # @10
                if clip[0] < i <= clip[1]:  # @11
                    dp[i] = min(dp[i], dp[clip[0]] + 1)  # @12
        return -1 if dp[time] == inf else dp[time]  # @16
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,24)
    data.range(len(a[0]),2,2)
    for row in a:
        for v in row:
            data.range(v,0,40)
        data.check(row[0] <= row[1], "起点不能晚于终点。")
    k = data.range(data.num(), 1, 40)
    return s.videoStitching(a, k)
