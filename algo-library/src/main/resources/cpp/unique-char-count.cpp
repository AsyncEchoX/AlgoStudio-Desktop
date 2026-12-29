class Solution {
public:
    int firstUniqChar(const string& text) { // @5
        vector<int> counts = vector<int>(26); // @6
        for (char ch : text) { // @7
            counts[static_cast<int>(ch) - static_cast<int>('a')] += 1; // @8
        }
        for (int i = 0; i < int(text.size()); ++i) { // @10
            if (counts[static_cast<int>(text[i]) - static_cast<int>('a')] == 1) { // @11
                return i; // @12
            }
        }
        return -1; // @15
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.firstUniqChar(text);
