class Solution {
public:
    int minCut(const string& text) { // @5
        int n = int(text.size()); // @6
        if (n == 0) { // @7
            return 0; // @8
        }
        vector<int> dp = vector<int>(n + 1); // @10
        for (int end = 0; end < n + 1; ++end) { // @11
            dp[end] = end - 1; // @12
        }
        for (int center = 0; center < n; ++center) { // @14
            for (int gap = 0; gap < 2; ++gap) { // @15
                int left = center; // @16
                int right = center + gap; // @17
                while (left >= 0 && right < n && text[left] == text[right]) { // @18
                    dp[right + 1] = std::min(dp[right + 1], dp[left] + 1); // @19
                    left -= 1; // @20
                    right += 1; // @21
                }
            }
        }
        return dp[n]; // @25
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 32, "text 长度应在 0 到 32 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.minCut(text);
