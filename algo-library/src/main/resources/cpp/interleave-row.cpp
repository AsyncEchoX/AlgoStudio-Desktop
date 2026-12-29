class Solution {
public:
    bool isInterleave(const string& a, const string& b, const string& target) { // @5
        if (int(a.size()) + int(b.size()) != int(target.size())) { // @6
            return false; // @7
        }
        if (int(a.size()) < int(b.size())) { // @9
            bool result = fillRow(b, a, target); // @10
            return result; // @11
        }
        bool result = fillRow(a, b, target); // @13
        return result; // @14
    }

    bool fillRow(const string& first, const string& second, const string& target) { // @17
        vector<bool> dp = vector<bool>(int(second.size()) + 1); // @18
        dp[0] = true; // @19
        for (int i = 0; i < int(first.size()) + 1; ++i) { // @20
            for (int j = 0; j < int(second.size()) + 1; ++j) { // @21
                if (i == 0 && j == 0) { // @22
                    continue; // @23
                }
                char ch = target[i + j - 1]; // @25
                bool up = i > 0 && bool(dp[j]) && first[i - 1] == ch; // @26
                bool left = j > 0 && bool(dp[j - 1]) && second[j - 1] == ch; // @27
                dp[j] = up || left; // @28
            }
        }
        return bool(dp[int(second.size())]); // @31
    }
};
%%
auto a = in.line();
auto b = in.line();
auto target = in.line();
in.check(0 <= int(a.size()) && int(a.size()) <= 20, "a 长度应在 0 到 20 之间。"s);
for (char symbol : a) {
    in.check(32 <= static_cast<int>(symbol) && static_cast<int>(symbol) <= 126, "请对照题目限定的字符范围输入。"s);
}
in.check(0 <= int(b.size()) && int(b.size()) <= 20, "b 长度应在 0 到 20 之间。"s);
for (char symbol : b) {
    in.check(32 <= static_cast<int>(symbol) && static_cast<int>(symbol) <= 126, "请对照题目限定的字符范围输入。"s);
}
in.check(0 <= int(target.size()) && int(target.size()) <= 40, "target 长度应在 0 到 40 之间。"s);
for (char symbol : target) {
    in.check(32 <= static_cast<int>(symbol) && static_cast<int>(symbol) <= 126, "请对照题目限定的字符范围输入。"s);
}
return s.isInterleave(a, b, target);
