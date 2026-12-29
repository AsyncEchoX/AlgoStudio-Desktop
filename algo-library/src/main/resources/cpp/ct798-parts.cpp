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
        if (i < right && (s[i] == '+' || s[i] == '-')) { // @15
            i += 1; // @16
        }
        int start = i; // @18
        while (i < right && s[i] >= '0' && s[i] <= '9') { // @19
            i += 1; // @20
        }
        int digits = i - start; // @22
        if (i < right && s[i] == '.') { // @23
            i += 1; // @24
            start = i; // @25
            while (i < right && s[i] >= '0' && s[i] <= '9') { // @26
                i += 1; // @27
            }
            digits += i - start; // @29
        }
        if (digits == 0) { // @31
            return false; // @32
        }
        if (i < right && (s[i] == 'e' || s[i] == 'E')) { // @34
            i += 1; // @35
            if (i < right && (s[i] == '+' || s[i] == '-')) { // @36
                i += 1; // @37
            }
            start = i; // @39
            while (i < right && s[i] >= '0' && s[i] <= '9') { // @40
                i += 1; // @41
            }
            if (i == start) { // @43
                return false; // @44
            }
        }
        return i == right; // @47
    }
};
%%
auto t=in.line();
in.check(regex_match(t,regex("[a-zA-Z0-9+. -]{0,50}")),"文本无效。");
return s.isNumber(t);
