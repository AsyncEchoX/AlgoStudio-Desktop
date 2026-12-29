class Solution {
public:
    int longestSubstring(const string& text, int k) { // @5
        int best = splitRange(text, 0, int(text.size()), k); // @6
        return best; // @7
    }

    int splitRange(const string& text, int start, int end, int k) { // @10
        if (end - start < k) { // @11
            return 0; // @12
        }
        vector<int> freq = vector<int>(26); // @14
        for (int i = start; i < end; ++i) { // @15
            freq[text[i] - 'a'] += 1; // @16
        }
        int left = start; // @18
        int best = 0; // @19
        for (int i = start; i < end; ++i) { // @20
            if (freq[text[i] - 'a'] < k) { // @21
                int length = splitRange(text, left, i, k); // @22
                best = std::max(best, length); // @23
                left = i + 1; // @24
            }
        }
        if (left == start) { // @27
            return end - start; // @28
        }
        int tail = splitRange(text, left, end, k); // @30
        return std::max(best, tail); // @31
    }
};
%%
auto text = in.line();
auto k = in.num();
in.check(0 <= int(text.size()) && int(text.size()) <= 36, "text 长度应在 0 到 36 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(1 <= k && k <= 1000, "k 取值为 1 至 1000。"s);
return s.longestSubstring(text, k);
