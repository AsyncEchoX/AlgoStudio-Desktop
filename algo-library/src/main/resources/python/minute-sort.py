class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findMinDifference(self, times: list[str]) -> int:  # @5
        minutes = [0] * (len(times))  # @6
        for i in range(len(times)):  # @7
            minutes[i] = int(times[i][:2]) * 60 + int(times[i][3:])  # @8
        minutes.sort()  # @10
        best = minutes[0] + 1440 - minutes[len(minutes) - 1]  # @11
        for i in range(1, len(minutes)):  # @12
            best = min(best, minutes[i] - minutes[i - 1])  # @13
        return best  # @15
# %%
def solve(data, s):
    times = data.words()
    data.check(2 <= len(times) and len(times) <= 48, "请输入 2 至 48 条记录。")
    for timestamp in times:
        data.check(len(timestamp) == 5 and timestamp[2] == ':', "时刻格式应为 HH:mm。")
        data.check(('0' <= timestamp[0] <= '9') and ('0' <= timestamp[1] <= '9') and ('0' <= timestamp[3] <= '9') and ('0' <= timestamp[4] <= '9'), "请用数字表示时和分。")
        data.check(int(timestamp[:2]) <= 23 and int(timestamp[3:]) <= 59, "请检查时和分的范围。")
    return s.findMinDifference(times)
