class Solution {
public:
    int titleToNumber(const string& column) { // @5
        long long factor = static_cast<long long>(1); // @6
        long long number = static_cast<long long>(0); // @7
        for (int i = int(column.size()) - 1; i > -1; --i) { // @8
            number += factor * (static_cast<int>(column[i]) - 64); // @9
            factor *= 26; // @10
        }
        return static_cast<int>(number); // @12
    }
};
%%
auto column = in.line();
in.check(1 <= int(column.size()) && int(column.size()) <= 7, "column 长度应在 1 到 7 之间。"s);
for (char symbol : column) {
    in.check("ABCDEFGHIJKLMNOPQRSTUVWXYZ"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(int(column.size()) < 7 || column <= "FXSHRXW"s, "列号不能超过 2147483647。"s);
return s.titleToNumber(column);
