class Solution {
public:
    bool repeatedSubstringPattern(const string& text) { // @5
        int n = int(text.size()); // @6
        vector<int> prefix = vector<int>(n); // @7
        int j = 0; // @8
        for (int i = 1; i < n; ++i) { // @9
            while (j > 0 && text[i] != text[j]) { // @10
                j = prefix[j - 1]; // @11
            }
            if (text[i] == text[j]) { // @13
                j += 1; // @14
            }
            prefix[i] = j; // @16
        }
        int period = n - prefix[n - 1]; // @18
        return period < n && n % period == 0; // @19
    }
};
%%
auto text = in.line();
in.check(1 <= int(text.size()) && int(text.size()) <= 80, "text 长度应在 1 到 80 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.repeatedSubstringPattern(text);
