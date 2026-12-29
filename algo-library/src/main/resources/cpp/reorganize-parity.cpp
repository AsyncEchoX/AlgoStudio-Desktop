class Solution {
public:
    string reorganizeString(const string& text) { // @5
        int n = int(text.size()); // @6
        vector<int> counts = vector<int>(26); // @7
        for (char ch : text) { // @8
            counts[static_cast<int>(ch) - static_cast<int>('a')] += 1; // @9
        }
        int best = 0; // @11
        for (int code = 0; code < 26; ++code) { // @12
            if (counts[code] > counts[best]) { // @13
                best = code; // @14
            }
        }
        if (counts[best] * 2 > n + 1) { // @17
            return ""s; // @18
        }
        vector<char> out = vector<char>(n); // @20
        int pos = 0; // @21
        for (int turn = 0; turn < 27; ++turn) { // @22
            int code = turn == 0 ? best : turn - 1; // @23
            while (counts[code] > 0) { // @24
                if (pos >= n) { // @25
                    pos = 1; // @26
                }
                out[pos] = char(static_cast<int>('a') + code); // @28
                pos += 2; // @29
                counts[code] -= 1; // @30
            }
        }
        return string(out.begin(), out.end()); // @33
    }
};
%%
auto text = in.line();
in.check(1 <= int(text.size()) && int(text.size()) <= 50, "text 长度应在 1 到 50 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.reorganizeString(text);
