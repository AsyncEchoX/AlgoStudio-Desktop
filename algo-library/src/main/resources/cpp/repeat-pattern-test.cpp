class Solution {
public:
    bool repeatedSubstringPattern(const string& text) { // @5
        int n = int(text.size()); // @6
        for (int length = 1; length < n / 2 + 1; ++length) { // @7
            if (n % length != 0) { // @8
                continue; // @9
            }
            bool valid = true; // @11
            for (int i = length; i < n; ++i) { // @12
                if (text[i] != text[i % length]) { // @13
                    valid = false; // @14
                    break; // @15
                }
            }
            if (valid) { // @18
                return true; // @19
            }
        }
        return false; // @22
    }
};
%%
auto text = in.line();
in.check(1 <= int(text.size()) && int(text.size()) <= 80, "text 长度应在 1 到 80 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.repeatedSubstringPattern(text);
