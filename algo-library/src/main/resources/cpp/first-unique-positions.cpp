class Solution {
public:
    char firstUniqChar(const string& text) { // @5
        vector<int> pos = vector<int>(26); // @6
        fill(pos.begin(), pos.end(), -1); // @7
        for (int i = 0; i < int(text.size()); ++i) { // @8
            int slot = static_cast<int>(text[i]) - 97; // @9
            if (pos[slot] == -1) { // @10
                pos[slot] = i; // @11
            } else { // @12
                pos[slot] = -2; // @13
            }
        }
        int best = int(text.size()); // @16
        for (int j : pos) { // @17
            if (j >= 0) { // @18
                best = std::min(best, j); // @19
            }
        }
        if (best == int(text.size())) { // @22
            return ' '; // @23
        }
        return text[best]; // @25
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
char result=s.firstUniqChar(text); return result==32?string("[空格]"):string(1,result);
