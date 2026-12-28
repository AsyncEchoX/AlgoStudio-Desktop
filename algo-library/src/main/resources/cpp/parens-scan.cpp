class Solution {
public:
    int longestValidParentheses(const string& s) { // @5
        int n = int(s.size()), best = 0; // @6
        for (int pass = 0; pass < 2; pass++) { // @7
            int left = 0, right = 0; // @8
            for (int k = 0; k < n; k++) { // @9
                int i = pass == 0 ? k : n - 1 - k; // @10
                if (s[i] == '(') left++; // @11
                else right++; // @12
                bool broken = pass == 0 ? right > left : left > right; // @13
                if (broken) { // @14
                    left = right = 0; // @15
                } else if (left == right) { // @16
                    best = max(best, left + right); // @17
                }
            }
        }
        return best; // @21
    }
};
%%
auto text = in.line();
in.check(text.size() <= 80 && text.find_first_not_of("()") == string::npos, "仅接受至多 80 个圆括号");
return s.longestValidParentheses(text);
