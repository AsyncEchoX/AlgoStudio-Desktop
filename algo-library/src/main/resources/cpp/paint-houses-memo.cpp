class Solution {
public:
    int minCost(vector<vector<int>>& costs) { // @5
        vector<vector<int>> memo = vector<vector<int>>(int(costs.size()), vector<int>(4)); // @6
        int answer = paint(costs, 0, 3, memo); // @7
        return answer; // @8
    }

    int paint(vector<vector<int>>& costs, int index, int prev, vector<vector<int>>& memo) { // @11
        if (index == int(costs.size())) { // @12
            return 0; // @13
        }
        if (memo[index][prev] > 0) { // @15
            return memo[index][prev]; // @16
        }
        int best = 1000000000; // @18
        for (int color = 0; color < 3; ++color) { // @19
            if (color != prev) { // @20
                int rest = paint(costs, index + 1, color, memo); // @21
                best = std::min(best, costs[index][color] + rest); // @22
            }
        }
        memo[index][prev] = best; // @25
        return best; // @26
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
