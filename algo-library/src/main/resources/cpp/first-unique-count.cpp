class Solution {
public:
    char firstUniqChar(const string& text) { // @5
        vector<int> count = vector<int>(26); // @6
        for (char ch : text) { // @7
            count[static_cast<int>(ch) - 97] += 1; // @8
        }
        for (char ch : text) { // @10
            if (count[static_cast<int>(ch) - 97] == 1) { // @11
                return ch; // @12
            }
        }
        return ' '; // @15
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
char result=s.firstUniqChar(text); return result==32?string("[空格]"):string(1,result);
