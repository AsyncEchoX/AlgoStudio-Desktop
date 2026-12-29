class Solution {
public:
    bool isNumber(const string& s) { // @5
        int n = int(s.size()); // @6
        vector<vector<int>> table = {{2, 1, 4, -1, -1}, {2, -1, 4, -1, -1}, {2, -1, 3, 6, -1}, {5, -1, -1, 6, -1}, {5, -1, -1, -1, -1}, {5, -1, -1, 6, -1}, {8, 7, -1, -1, -1}, {8, -1, -1, -1, -1}, {8, -1, -1, -1, -1}}; // @7
        int state = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            char c = s[i]; // @10
            int kind = 4; // @11
            if ('0' <= c && c <= '9') { // @12
                kind = 0; // @13
            }
            if (c == '+' || c == '-') { // @15
                kind = 1; // @16
            }
            if (c == '.') { // @18
                kind = 2; // @19
            }
            if (c == 'e' || c == 'E') { // @21
                kind = 3; // @22
            }
            state = table[state][kind]; // @24
            if (state < 0) { // @25
                return false; // @26
            }
        }
        return state == 2 || state == 3 || state == 5 || state == 8; // @29
    }
};
%%
auto text = in.line();
in.check(!text.empty() && text.size() <= 64, "长度超出范围。");
for (char c : text) in.check(32 <= c && c <= 126, "需要可打印 ASCII 字符。");
return s.isNumber(text);
