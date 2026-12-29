class Solution {
public:
    int longestPalindrome(const string& text) { // @5
        vector<int> freq = vector<int>(128); // @6
        for (char ch : text) { // @7
            freq[static_cast<int>(ch)] += 1; // @8
        }
        int length = 0; // @10
        for (int amount : freq) { // @11
            length += amount / 2 * 2; // @12
        }
        if (length < int(text.size())) { // @14
            length += 1; // @15
        }
        return length; // @17
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.longestPalindrome(text);
