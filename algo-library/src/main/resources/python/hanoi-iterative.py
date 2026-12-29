class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def hanota(self, disks: list[int]) -> list[int]:  # @5
        towers = []  # @6
        for i in range(3):  # @7
            towers.append([])  # @8
        for disk in disks:  # @10
            towers[0].append(disk)  # @11
        n = len(disks)  # @13
        first = 2 if n % 2 == 1 else 1  # @14
        second = 3 - first  # @15
        moves = (1 << n) - 1  # @16
        for step in range(moves):  # @17
            x = 0 if step % 3 != 2 else first  # @18
            y = first if step % 3 == 0 else second  # @19
            if len(towers[x]) == 0 or len(towers[y]) > 0 and towers[y][-1] < towers[x][-1]:  # @20
                old = x  # @21
                x = y  # @22
                y = old  # @23
            disk = towers[x][-1]  # @25
            towers[x].pop()  # @26
            towers[y].append(disk)  # @27
        return towers[2]  # @29
# %%
def solve(data, s):
    disks = data.ints()
    data.check(0 <= len(disks) and len(disks) <= 7, "disks 长度应在 0 到 7 之间。")
    for item in disks:
        data.check(0 <= item and item <= 100, "disks 每个值应在 0 至 100 之间。")
    for jIn in range(1, len(disks)):
        data.check(disks[jIn] < disks[jIn - 1], "请从柱底到柱顶按严格递减顺序输入。")
    return s.hanota(disks)
