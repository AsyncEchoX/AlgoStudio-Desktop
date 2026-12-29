class Solution {
public:
    string longestDupSubstring(const string& text) { // @5
        int best = 0; // @6
        int start = 0; // @7
        for (int gap = 1; gap < int(text.size()); ++gap) { // @8
            int run = 0; // @9
            for (int i = 0; i < int(text.size()) - gap; ++i) { // @10
                if (text[i] == text[i + gap]) { // @11
                    run += 1; // @12
                    int pos = i - run + 1; // @13
                    if (run > best || run == best && pos < start) { // @14
                        start = pos; // @15
                        best = run; // @16
                    }
                } else { // @18
                    run = 0; // @19
                }
            }
        }
        return text.substr(start, (start + best) - start); // @23
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 24, "text 长度应在 0 到 24 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.longestDupSubstring(text);
