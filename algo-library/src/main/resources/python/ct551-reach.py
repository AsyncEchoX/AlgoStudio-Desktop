class Solution:  # @4 封装本题解法。
    def videoStitching(self, clips: list[list[int]], time: int) -> int:  # @5
        reach = [0] * time  # @6
        for clip in clips:  # @7
            if clip[0] < time:  # @8
                start = clip[0]  # @9
                reach[start] = max(reach[start], clip[1])  # @10
        used, end, far = 0, 0, 0  # @13
        for i in range(time):  # @14
            far = max(far, reach[i])  # @15
            if i == end:  # @16
                if far <= end:  # @17
                    return -1  # @18
                end = far  # @20
                used += 1  # @21
        return used  # @24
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
