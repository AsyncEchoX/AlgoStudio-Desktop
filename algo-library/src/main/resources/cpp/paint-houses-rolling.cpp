class Solution {
public:
    int minCost(vector<vector<int>>& costs) { // @5
        int red = 0; // @6
        int blue = 0; // @7
        int green = 0; // @8
        for (const auto& row : costs) { // @9
            int nextRed = row[0] + std::min(blue, green); // @10
            int nextBlue = row[1] + std::min(red, green); // @11
            int nextGreen = row[2] + std::min(red, blue); // @12
            red = nextRed; // @13
            blue = nextBlue; // @14
            green = nextGreen; // @15
        }
        return std::min(red, std::min(blue, green)); // @17
    }
};
%%
auto costs = in.grid();
in.check(0 <= int(costs.size()) && int(costs.size()) <= 24, "矩阵行数超出范围。"s);
for (const auto& rowCheck : costs) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 3, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(1 <= cell && cell <= 100000, "请检查矩阵中的值。"s);
    }
}
in.check(int(costs.size()) == 0 || int(costs[0].size()) == 3, "每座房子必须给出三种颜色的费用。"s);
return s.minCost(costs);
