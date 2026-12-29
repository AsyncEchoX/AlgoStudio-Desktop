class Solution {
public:
    int numDistinct(const string& source, const string& target) { // @5
        vector<int> dp = vector<int>(int(target.size()) + 1); // @6
        dp[0] = 1; // @7
        for (int i = 0; i < int(source.size()); ++i) { // @8
            for (int j = std::min(int(target.size()), i + 1); j > 0; --j) { // @9
                if (source[i] == target[j - 1]) { // @10
                    dp[j] += dp[j - 1]; // @11
                }
            }
        }
        return dp[int(target.size())]; // @15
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
