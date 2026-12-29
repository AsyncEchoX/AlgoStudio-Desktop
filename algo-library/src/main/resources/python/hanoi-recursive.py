class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def hanota(self, disks: list[int]) -> list[int]:  # @5
        towers = []  # @6
        for i in range(3):  # @7
            towers.append([])  # @8
        for disk in disks:  # @10
            towers[0].append(disk)  # @11
        self.move(towers, len(disks), 0, 1, 2)  # @13
        return towers[2]  # @14

    def move(self, towers: list[list[int]], n: int, source: int, spare: int, target: int) -> None:  # @17
        if n == 0:  # @18
            return  # @19
        self.move(towers, n - 1, source, target, spare)  # @21
        disk = towers[source][-1]  # @22
        towers[source].pop()  # @23
        towers[target].append(disk)  # @24
        self.move(towers, n - 1, spare, source, target)  # @25
        return  # @26
# %%
def solve(data, s):
    disks = data.ints()
    data.check(0 <= len(disks) and len(disks) <= 7, "disks 长度应在 0 到 7 之间。")
    for item in disks:
        data.check(0 <= item and item <= 100, "disks 每个值应在 0 至 100 之间。")
    for jIn in range(1, len(disks)):
        data.check(disks[jIn] < disks[jIn - 1], "请从柱底到柱顶按严格递减顺序输入。")
    return s.hanota(disks)
