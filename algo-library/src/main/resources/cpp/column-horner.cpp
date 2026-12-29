class Solution {
public:
    int titleToNumber(const string& column) { // @5
        int number = 0; // @6
        for (char ch : column) { // @7
            int value = static_cast<int>(ch) - 64; // @8
            number = number * 26 + value; // @9
        }
        return number; // @11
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
