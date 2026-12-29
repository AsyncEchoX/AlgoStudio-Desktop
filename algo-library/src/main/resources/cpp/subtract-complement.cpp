class Solution {
public:
    string subtractStrings(string a, string b) { // @5
        int i = 0; // @6
        while (i + 1 < int(a.size()) && a[i] == '0') { // @7
            i += 1; // @8
        }
        a = a.substr(i, (int(a.size())) - i); // @10
        int j = 0; // @11
        while (j + 1 < int(b.size()) && b[j] == '0') { // @12
            j += 1; // @13
        }
        b = b.substr(j, (int(b.size())) - j); // @15
        if (a == b) { // @16
            return "0"s; // @17
        }
        bool negative = int(a.size()) < int(b.size()) || int(a.size()) == int(b.size()) && a < b; // @19
        if (negative) { // @20
            string temp = a; // @21
            a = b; // @22
            b = temp; // @23
        }
        string sign = negative ? "-"s : ""s; // @25
        string padded = string(int(a.size()) - int(b.size()), '0') + b; // @26
        vector<char> digits = vector<char>(int(a.size())); // @27
        int carry = 1; // @28
        for (int pos = int(a.size()) - 1; pos > -1; --pos) { // @29
            int value = (a[pos] - '0') + 9 - (padded[pos] - '0') + carry; // @30
            digits[pos] = char(48 + value % 10); // @31
            carry = value / 10; // @32
        }
        string text = string(digits.begin(), digits.end()); // @34
        int start = 0; // @35
        while (start + 1 < int(text.size()) && text[start] == '0') { // @36
            start += 1; // @37
        }
        return sign + text.substr(start, (int(text.size())) - start); // @39
    }
};
%%
auto a = in.line();
auto b = in.line();
in.check(1 <= int(a.size()) && int(a.size()) <= 96, "a 长度应在 1 到 96 之间。"s);
for (char symbol : a) {
    in.check("0123456789"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(1 <= int(b.size()) && int(b.size()) <= 96, "b 长度应在 1 到 96 之间。"s);
for (char symbol : b) {
    in.check("0123456789"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.subtractStrings(a, b);
