class Solution {
public:
    bool validPalindrome(const string& text) { // @5
        if (text == string(text.rbegin(), text.rend())) { // @6
            return true; // @7
        }
        for (int i = 0; i < int(text.size()); ++i) { // @9
            string candidate = text.substr(0, i - 0) + text.substr(i + 1, (int(text.size())) - (i + 1)); // @10
            if (candidate == string(candidate.rbegin(), candidate.rend())) { // @11
                return true; // @12
            }
        }
        return false; // @15
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 60, "text 长度应在 0 到 60 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.validPalindrome(text);
