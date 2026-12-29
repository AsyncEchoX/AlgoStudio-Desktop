class Solution {
public:
    bool isNumber(string s) { // @5
        int n = int(s.size()); // @6
        int i = 0; // @7
        int right = n; // @8
        while (i < right && s[i] == ' ') { // @9
            i += 1; // @10
        }
        while (i < right && s[right - 1] == ' ') { // @12
            right -= 1; // @13
        }
        bool dot = false; // @15
        bool exp = false; // @16
        bool digit = false; // @17
        int left = i; // @18
        while (i < right) { // @19
            char c = s[i]; // @20
            if (c >= '0' && c <= '9') { // @21
                digit = true; // @22
            }
            else { // @24
                if (c == '.' && dot == false && exp == false) { // @25
                    dot = true; // @26
                }
                else { // @28
                    if ((c == 'e' || c == 'E') && digit && exp == false) { // @29
                        exp = true; // @30
                        digit = false; // @31
                    }
                    else { // @33
                        bool sign = c == '+' || c == '-'; // @34
                        bool first = i == left || s[i - 1] == 'e' || s[i - 1] == 'E'; // @35
                        if (sign == false || first == false) { // @36
                            return false; // @37
                        }
                    }
                }
            }
            i += 1; // @42
        }
        return digit; // @44
    }
};
%%
auto t=in.line();
in.check(regex_match(t,regex("[a-zA-Z0-9+. -]{0,50}")),"文本无效。");
return s.isNumber(t);
