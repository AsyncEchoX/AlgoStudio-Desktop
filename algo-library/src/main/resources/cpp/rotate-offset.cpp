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
        for (int offset = 0; offset < n; ++offset) { // @13
            int i = 0; // @14
            while (i < n && text[(offset + i) % n] == goal[i]) { // @15
                i += 1; // @16
            }
            if (i == n) { // @18
                return true; // @19
            }
        }
        return false; // @22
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
