class Solution {
public:
    string add36(const string& a, const string& b) { // @5
        string alphabet = "0123456789abcdefghijklmnopqrstuvwxyz"s; // @6
        int i = int(a.size()) - 1; // @7
        int j = int(b.size()) - 1; // @8
        int carry = 0; // @9
        string digits = string(); // @10
        while (i >= 0 || j >= 0 || carry > 0) { // @11
            int total = carry; // @12
            if (i >= 0) { // @13
                total += int(alphabet.find(a[i])); // @14
                i -= 1; // @15
            }
            if (j >= 0) { // @17
                total += int(alphabet.find(b[j])); // @18
                j -= 1; // @19
            }
            digits.push_back(alphabet[total % 36]); // @21
            carry = total / 36; // @22
        }
        while (int(digits.size()) > 1 && digits[int(digits.size()) - 1] == '0') { // @24
            digits.pop_back(); // @25
        }
        string backward = digits; // @27
        return string(backward.rbegin(), backward.rend()); // @28
    }
};
%%
auto a = in.line();
auto b = in.line();
in.check(1 <= int(a.size()) && int(a.size()) <= 80, "a 长度应在 1 到 80 之间。"s);
for (char symbol : a) {
    in.check("0123456789abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(1 <= int(b.size()) && int(b.size()) <= 80, "b 长度应在 1 到 80 之间。"s);
for (char symbol : b) {
    in.check("0123456789abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.add36(a, b);
