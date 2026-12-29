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
        string out = string(); // @26
        int borrow = 0; // @27
        i = int(a.size()) - 1; // @28
        j = int(b.size()) - 1; // @29
        while (i >= 0) { // @30
            int value = (a[i] - '0') - borrow; // @31
            if (j >= 0) { // @32
                value -= (b[j] - '0'); // @33
            }
            borrow = 0; // @35
            if (value < 0) { // @36
                value += 10; // @37
                borrow = 1; // @38
            }
            out.push_back(char(48 + value)); // @40
            i -= 1; // @41
            j -= 1; // @42
        }
        while (int(out.size()) > 1 && out[int(out.size()) - 1] == '0') { // @44
            out.pop_back(); // @45
        }
        string digits = out; // @47
        return sign + string(digits.rbegin(), digits.rend()); // @48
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
