class Solution {
public:
    int numDistinct(const string& source, const string& target) { // @5
        vector<vector<int>> memo = vector<vector<int>>(int(source.size()) + 1, vector<int>(int(target.size()) + 1)); // @6
        for (int i = 0; i < int(memo.size()); ++i) { // @7
            fill(memo[i].begin(), memo[i].end(), -1); // @8
        }
        int total = countWays(source, target, 0, 0, memo); // @10
        return total; // @11
    }

    int countWays(const string& source, const string& target, int i, int j, vector<vector<int>>& memo) { // @14
        if (j == int(target.size())) { // @15
            return 1; // @16
        }
        if (int(source.size()) - i < int(target.size()) - j) { // @18
            return 0; // @19
        }
        if (memo[i][j] >= 0) { // @21
            return memo[i][j]; // @22
        }
        int count = countWays(source, target, i + 1, j, memo); // @24
        if (source[i] == target[j]) { // @25
            count += countWays(source, target, i + 1, j + 1, memo); // @26
        }
        memo[i][j] = count; // @28
        return count; // @29
    }
};
%%
auto source = in.line();
auto target = in.line();
in.check(0 <= int(source.size()) && int(source.size()) <= 32, "source 长度应在 0 到 32 之间。"s);
for (char symbol : source) {
    in.check(32 <= static_cast<int>(symbol) && static_cast<int>(symbol) <= 126, "请对照题目限定的字符范围输入。"s);
}
in.check(0 <= int(target.size()) && int(target.size()) <= 32, "target 长度应在 0 到 32 之间。"s);
for (char symbol : target) {
    in.check(32 <= static_cast<int>(symbol) && static_cast<int>(symbol) <= 126, "请对照题目限定的字符范围输入。"s);
}
return s.numDistinct(source, target);
