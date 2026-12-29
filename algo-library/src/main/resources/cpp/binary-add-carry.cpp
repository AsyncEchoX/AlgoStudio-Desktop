class Solution {
public:
    string addBinary(const string& a, const string& b) { // @5
        int i = int(a.size()) - 1; // @6
        int j = int(b.size()) - 1; // @7
        int carry = 0; // @8
        string out = string(); // @9
        while (i >= 0 || j >= 0 || carry != 0) { // @10
            int total = carry; // @11
            if (i >= 0) { // @12
                total += static_cast<int>(a[i]) - static_cast<int>('0'); // @13
                i -= 1; // @14
            }
            if (j >= 0) { // @16
                total += static_cast<int>(b[j]) - static_cast<int>('0'); // @17
                j -= 1; // @18
            }
            out.push_back(char(static_cast<int>('0') + total % 2)); // @20
            carry = total / 2; // @21
        }
        return string(out.rbegin(), out.rend()); // @23
    }
};
%%
auto a = in.line();
auto b = in.line();
in.check(1 <= int(a.size()) && int(a.size()) <= 64, "a 长度应在 1 到 64 之间。"s);
for (char symbol : a) {
    in.check("01"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(int(a.size()) == 1 || a[0] != '0', "请去掉前导零。"s);
in.check(1 <= int(b.size()) && int(b.size()) <= 64, "b 长度应在 1 到 64 之间。"s);
for (char symbol : b) {
    in.check("01"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(int(b.size()) == 1 || b[0] != '0', "请去掉前导零。"s);
return s.addBinary(a, b);
