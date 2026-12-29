class Solution {
public:
    bool isNumber(const string& s) { // @5
        int n = int(s.size()); // @6
        bool digit = false; // @7
        bool dot = false; // @8
        bool exp = false; // @9
        for (int i = 0; i < n; ++i) { // @10
            char c = s[i]; // @11
            if ('0' <= c && c <= '9') { // @12
                digit = true; // @13
                continue; // @14
            }
            if (c == '+' || c == '-') { // @16
                bool allowed = i == 0 || s[i-1] == 'e' || s[i-1] == 'E'; // @17
                if (allowed) { // @18
                    continue; // @19
                }
                return false; // @21
            }
            if (c == '.') { // @23
                if (dot || exp) { // @24
                    return false; // @25
                }
                dot = true; // @27
                continue; // @28
            }
            if (c == 'e' || c == 'E') { // @30
                if (exp || !digit) { // @31
                    return false; // @32
                }
                exp = true; // @34
                digit = false; // @35
                continue; // @36
            }
            return false; // @38
        }
        return digit; // @40
    }
};
%%
auto text = in.line();
in.check(!text.empty() && text.size() <= 64, "长度超出范围。");
for (char c : text) in.check(32 <= c && c <= 126, "需要可打印 ASCII 字符。");
return s.isNumber(text);
