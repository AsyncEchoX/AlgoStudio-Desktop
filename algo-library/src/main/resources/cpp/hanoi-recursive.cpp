class Solution {
public:
    vector<int> hanota(vector<int>& disks) { // @5
        vector<vector<int>> towers = vector<vector<int>>(); // @6
        for (int i = 0; i < 3; ++i) { // @7
            towers.push_back(vector<int>()); // @8
        }
        for (int disk : disks) { // @10
            towers[0].push_back(disk); // @11
        }
        move(towers, int(disks.size()), 0, 1, 2); // @13
        return towers[2]; // @14
    }

    void move(vector<vector<int>>& towers, int n, int source, int spare, int target) { // @17
        if (n == 0) { // @18
            return; // @19
        }
        move(towers, n - 1, source, target, spare); // @21
        int disk = towers[source].back(); // @22
        towers[source].pop_back(); // @23
        towers[target].push_back(disk); // @24
        move(towers, n - 1, spare, source, target); // @25
        return; // @26
    }
};
%%
auto disks = in.ints();
in.check(0 <= int(disks.size()) && int(disks.size()) <= 7, "disks 长度应在 0 到 7 之间。"s);
for (int item : disks) {
    in.check(0 <= item && item <= 100, "disks 每个值应在 0 至 100 之间。"s);
}
for (int jIn = 1; jIn < int(disks.size()); ++jIn) {
    in.check(disks[jIn] < disks[jIn - 1], "请从柱底到柱顶按严格递减顺序输入。"s);
}
return s.hanota(disks);
