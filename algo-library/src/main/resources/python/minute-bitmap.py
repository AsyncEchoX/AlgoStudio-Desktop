class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findMinDifference(self, times: list[str]) -> int:  # @5
        buckets = [0] * 48  # @6
        for clock in times:  # @7
            minute = int(clock[:2]) * 60 + int(clock[3:])  # @8
            slot = minute // 30  # @9
            bit = 1 << minute % 30  # @10
            if (buckets[slot] & bit) != 0:  # @11
                return 0  # @12
            buckets[slot] |= bit  # @14
        first = 1440  # @16
        prev = -1  # @17
        best = 1440  # @18
        for block in range(48):  # @19
            if buckets[block] == 0:  # @20
                continue  # @21
            for pos in range(30):  # @23
                if (buckets[block] & (1 << pos)) == 0:  # @24
                    continue  # @25
                now = block * 30 + pos  # @27
                if prev >= 0:  # @28
                    best = min(best, now - prev)  # @29
                first = min(first, now)  # @31
                prev = now  # @32
        return min(best, first + 1440 - prev)  # @35
# %%
def solve(data, s):
    times = data.words()
    data.check(2 <= len(times) and len(times) <= 48, "请输入 2 至 48 条记录。")
    for timestamp in times:
        data.check(len(timestamp) == 5 and timestamp[2] == ':', "时刻格式应为 HH:mm。")
        data.check(('0' <= timestamp[0] <= '9') and ('0' <= timestamp[1] <= '9') and ('0' <= timestamp[3] <= '9') and ('0' <= timestamp[4] <= '9'), "请用数字表示时和分。")
        data.check(int(timestamp[:2]) <= 23 and int(timestamp[3:]) <= 59, "请检查时和分的范围。")
    return s.findMinDifference(times)
