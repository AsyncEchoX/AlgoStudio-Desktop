class Solution {
public:
    bool isAdditiveNumber(const string& text) { // @5
        int n = int(text.size()); // @6
        for (int i = 1; i < n; ++i) { // @7
            if (i > 1 && text[0] == '0') { // @8
                break; // @9
            }
            for (int j = i + 1; j < n; ++j) { // @11
                if (n - j < std::max(i, j - i)) { // @12
                    break; // @13
                }
                if (j > i + 1 && text[i] == '0') { // @15
                    break; // @16
                }
                string a = text.substr(0, i - 0); // @18
                string b = text.substr(i, j - i); // @19
                int pos = j; // @20
                while (pos < n) { // @21
                    string total = addText(a, b); // @22
                    if (pos + int(total.size()) > n || text.substr(pos, (pos + int(total.size())) - pos) != total) { // @23
                        break; // @24
                    }
                    pos += int(total.size()); // @26
                    a = b; // @27
                    b = total; // @28
                }
                if (pos == n) { // @30
                    return true; // @31
                }
            }
        }
        return false; // @35
    }

    string addText(const string& a, const string& b) { // @38
        int i = int(a.size()) - 1; // @39
        int j = int(b.size()) - 1; // @40
        int carry = 0; // @41
        string digits = string(); // @42
        while (i >= 0 || j >= 0 || carry > 0) { // @43
            int total = carry; // @44
            if (i >= 0) { // @45
                total += (a[i] - '0'); // @46
                i -= 1; // @47
            }
            if (j >= 0) { // @49
                total += (b[j] - '0'); // @50
                j -= 1; // @51
            }
            digits.push_back(char(48 + total % 10)); // @53
            carry = total / 10; // @54
        }
        string backward = digits; // @56
        return string(backward.rbegin(), backward.rend()); // @57
    }
};
%%
auto text = in.line();
in.check(3 <= int(text.size()) && int(text.size()) <= 35, "text 长度应在 3 到 35 之间。"s);
for (char symbol : text) {
    in.check("0123456789"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.isAdditiveNumber(text);
