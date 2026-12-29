class Solution {
public:
    int longestPalindrome(const string& text) { // @5
        unordered_set<char> pending = unordered_set<char>(); // @6
        int result = 0; // @7
        for (char ch : text) { // @8
            if (pending.contains(ch)) { // @9
                pending.erase(ch); // @10
                result += 2; // @11
            } else { // @12
                pending.insert(ch); // @13
            }
        }
        if (int(pending.size()) > 0) { // @16
            result += 1; // @17
        }
        return result; // @19
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.longestPalindrome(text);
