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
        int n = int(disks.size()); // @13
        int first = n % 2 == 1 ? 2 : 1; // @14
        int second = 3 - first; // @15
        int moves = (1 << n) - 1; // @16
        for (int step = 0; step < moves; ++step) { // @17
            int x = step % 3 != 2 ? 0 : first; // @18
            int y = step % 3 == 0 ? first : second; // @19
            if (int(towers[x].size()) == 0 || int(towers[y].size()) > 0 && towers[y].back() < towers[x].back()) { // @20
                int old = x; // @21
                x = y; // @22
                y = old; // @23
            }
            int disk = towers[x].back(); // @25
            towers[x].pop_back(); // @26
            towers[y].push_back(disk); // @27
        }
        return towers[2]; // @29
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
