class Solution {
public:
    string longestDupSubstring(const string& text) { // @5
        int left = 1; // @6
        int right = int(text.size()) + 1; // @7
        int start = 0; // @8
        while (left < right) { // @9
            int mid = left + (right - left) / 2; // @10
            int pos = scan(text, mid); // @11
            if (pos >= 0) { // @12
                left = mid + 1; // @13
                start = pos; // @14
            } else { // @15
                right = mid; // @16
            }
        }
        return text.substr(start, (start + left - 1) - start); // @19
    }

    int scan(const string& text, int width) { // @22
        long long mod = 1000000007LL; // @23
        long long power = 1LL; // @24
        for (int i = 0; i < width; ++i) { // @25
            power = power * 31 % mod; // @26
        }
        long long code = 0LL; // @28
        unordered_map<long long, vector<int>> positions = unordered_map<long long, vector<int>>(); // @29
        int best = -1; // @30
        for (int i = 0; i < int(text.size()); ++i) { // @31
            code = (code * 31 + (text[i] - 'a' + 1)) % mod; // @32
            if (i >= width) { // @33
                code = (code + mod - (text[i - width] - 'a' + 1) * power % mod) % mod; // @34
            }
            if (i + 1 < width) { // @36
                continue; // @37
            }
            int j = i + 1 - width; // @39
            if (!positions.contains(code)) { // @40
                positions[code] = vector<int>(); // @41
            }
            for (int old : positions[code]) { // @43
                if (text.substr(old, (old + width) - old) == text.substr(j, (j + width) - j)) { // @44
                    best = best < 0 ? old : std::min(best, old); // @45
                    break; // @46
                }
            }
            positions[code].push_back(j); // @49
        }
        return best; // @51
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 24, "text 长度应在 0 到 24 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.longestDupSubstring(text);
