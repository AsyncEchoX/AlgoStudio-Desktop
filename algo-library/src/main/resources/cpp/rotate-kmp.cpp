class Solution {
public:
    bool rotateString(const string& text, const string& goal) { // @5
        int n = int(text.size()); // @6
        if (n != int(goal.size())) { // @7
            return false; // @8
        }
        if (n == 0) { // @10
            return true; // @11
        }
        vector<int> prefix = vector<int>(n); // @13
        for (int i = 1; i < n; ++i) { // @14
            int j = prefix[i - 1]; // @15
            while (j > 0 && goal[i] != goal[j]) { // @16
                j = prefix[j - 1]; // @17
            }
            if (goal[i] == goal[j]) { // @19
                j += 1; // @20
            }
            prefix[i] = j; // @22
        }
        int matched = 0; // @24
        for (int p = 0; p < 2 * n - 1; ++p) { // @25
            char ch = text[p % n]; // @26
            while (matched > 0 && goal[matched] != ch) { // @27
                matched = prefix[matched - 1]; // @28
            }
            if (goal[matched] == ch) { // @30
                matched += 1; // @31
            }
            if (matched == n) { // @33
                return true; // @34
            }
        }
        return false; // @37
    }
};
%%
auto text = in.line();
auto goal = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 60, "text 长度应在 0 到 60 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(0 <= int(goal.size()) && int(goal.size()) <= 60, "goal 长度应在 0 到 60 之间。"s);
for (char symbol : goal) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.rotateString(text, goal);
