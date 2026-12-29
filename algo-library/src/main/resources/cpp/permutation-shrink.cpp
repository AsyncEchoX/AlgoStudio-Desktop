class Solution {
public:
    bool checkInclusion(const string& pattern, const string& text) { // @5
        vector<int> remain = vector<int>(26); // @6
        for (char ch : pattern) { // @7
            remain[ch - 'a'] += 1; // @8
        }
        int left = 0; // @10
        for (int right = 0; right < int(text.size()); ++right) { // @11
            int current = text[right] - 'a'; // @12
            remain[current] -= 1; // @13
            while (remain[current] < 0) { // @14
                remain[text[left] - 'a'] += 1; // @15
                left += 1; // @16
            }
            if (right - left + 1 == int(pattern.size())) { // @18
                return true; // @19
            }
        }
        return false; // @22
    }
};
%%
auto pattern = in.line();
auto text = in.line();
in.check(1 <= int(pattern.size()) && int(pattern.size()) <= 24, "pattern 长度应在 1 到 24 之间。"s);
for (char symbol : pattern) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(1 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 1 到 64 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.checkInclusion(pattern, text);
