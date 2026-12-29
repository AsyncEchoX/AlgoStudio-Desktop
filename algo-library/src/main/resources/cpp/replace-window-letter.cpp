class Solution {
public:
    int characterReplacement(const string& text, int k) { // @5
        int best = 0; // @6
        vector<int> tested = vector<int>(26); // @7
        for (int j = 0; j < int(text.size()); ++j) { // @8
            char target = text[j]; // @9
            int code = static_cast<int>(target) - static_cast<int>('A'); // @10
            if (tested[code] != 0) { // @11
                continue; // @12
            }
            tested[code] = 1; // @14
            int left = 0; // @15
            int changes = 0; // @16
            for (int right = 0; right < int(text.size()); ++right) { // @17
                if (text[right] != target) { // @18
                    changes += 1; // @19
                }
                while (changes > k) { // @21
                    if (text[left] != target) { // @22
                        changes -= 1; // @23
                    }
                    left += 1; // @25
                }
                best = std::max(best, right - left + 1); // @27
            }
        }
        return best; // @30
    }
};
%%
auto text = in.line();
auto k = in.num();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("ABCDEFGHIJKLMNOPQRSTUVWXYZ"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(0 <= k && k <= int(text.size()), "替换次数为零至原串长度。"s);
return s.characterReplacement(text, k);
