class Solution {
public:
    string shortestPalindrome(const string& text) { // @5
        string rev = string(text.rbegin(), text.rend()); // @6
        string joined = text + "#"s + rev; // @7
        vector<int> prefix = vector<int>(int(joined.size())); // @8
        for (int i = 1; i < int(joined.size()); ++i) { // @9
            int j = prefix[i - 1]; // @10
            while (j > 0 && joined[i] != joined[j]) { // @11
                j = prefix[j - 1]; // @12
            }
            if (joined[i] == joined[j]) { // @14
                j += 1; // @15
            }
            prefix[i] = j; // @17
        }
        int length = prefix[int(joined.size()) - 1]; // @19
        return rev.substr(0, (int(text.size()) - length) - 0) + text; // @20
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 52, "text 长度应在 0 到 52 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.shortestPalindrome(text);
