class Solution {
public:
    bool patternMatching(const string& pattern, const string& value) { // @5
        int m = int(pattern.size()); // @6
        int n = int(value.size()); // @7
        int count = 0; // @8
        for (int i = 0; i < m; ++i) { // @9
            if (pattern[i] == 'a') { // @10
                ++count; // @11
            }
        }
        int other = m - count; // @14
        int limit = count == 0 ? 0 : n / count; // @15
        for (int x = 0; x <= limit; ++x) { // @16
            int left = n - x * count; // @17
            bool fits = other == 0 ? left == 0 : left % other == 0; // @18
            if (fits) { // @19
                int y = other == 0 ? 0 : left / other; // @20
                string a = "#"; // @21
                string b = "#"; // @22
                int pos = 0; // @23
                bool valid = true; // @24
                for (int i = 0; i < m; ++i) { // @25
                    bool first = pattern[i] == 'a'; // @26
                    int width = first ? x : y; // @27
                    string part = value.substr(pos, width); // @28
                    if (first) { // @29
                        if (a == "#") { // @30
                            a = part; // @31
                        }
                        valid = a == part; // @33
                    } else { // @34
                        if (b == "#") { // @35
                            b = part; // @36
                        }
                        valid = b == part; // @38
                    }
                    if (!valid) { // @40
                        break; // @41
                    }
                    pos += width; // @43
                }
                if (valid && (count == 0 || other == 0 || a != b)) { // @45
                    return true; // @46
                }
            }
        }
        return false; // @50
    }
};
%%
auto a=in.line(); in.range(int(a.size()),0,16);
for(char ch:a) in.check(string("ab").find(ch)!=string::npos,"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),0,24);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.patternMatching(a, b);
