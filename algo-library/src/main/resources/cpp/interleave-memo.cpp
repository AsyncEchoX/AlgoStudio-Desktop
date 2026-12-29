class Solution {
public:
    bool isInterleave(const string& a, const string& b, const string& target) { // @5
        if (int(a.size()) + int(b.size()) != int(target.size())) { // @6
            return false; // @7
        }
        vector<vector<bool>> failed = vector<vector<bool>>(int(a.size()) + 1, vector<bool>(int(b.size()) + 1)); // @9
        bool ok = walk(a, b, target, 0, 0, failed); // @10
        return ok; // @11
    }

    bool walk(const string& a, const string& b, const string& target, int i, int j, vector<vector<bool>>& failed) { // @14
        if (i + j == int(target.size())) { // @15
            return true; // @16
        }
        if (bool(failed[i][j])) { // @18
            return false; // @19
        }
        char ch = target[i + j]; // @21
        if (i < int(a.size()) && a[i] == ch) { // @22
            bool ok = walk(a, b, target, i + 1, j, failed); // @23
            if (ok) { // @24
                return true; // @25
            }
        }
        if (j < int(b.size()) && b[j] == ch) { // @28
            bool ok = walk(a, b, target, i, j + 1, failed); // @29
            if (ok) { // @30
                return true; // @31
            }
        }
        failed[i][j] = true; // @34
        return false; // @35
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
