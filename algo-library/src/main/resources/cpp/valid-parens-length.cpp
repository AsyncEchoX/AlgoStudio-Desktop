class Solution {
public:
    int longestValidParentheses(const string& s) { // @5
        vector<int> dp(s.size(), 0); // @6
        int best = 0; // @7
        for (int i = 1; i < int(s.size()); ++i) { // @8
            if (s[i] != ')') continue; // @9
            int inside = dp[i - 1]; // @10
            int j = i - inside - 1; // @11
            if (j >= 0 && s[j] == '(') { // @12
                int before = j > 0 ? dp[j - 1] : 0; // @13
                dp[i] = before + 2 + inside; // @14
                best = max(best, dp[i]); // @15
            } else { // @16
                dp[i] = 0; // @17
            }
        }
        return best; // @20
    }
};
%%
auto text = in.line();
in.check(text.size() <= 80 && text.find_first_not_of("()") == string::npos, "仅接受至多 80 个圆括号");
return s.longestValidParentheses(text);
