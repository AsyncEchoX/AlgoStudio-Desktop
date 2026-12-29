class Solution {
public:
    int strStr(const u16string& text, const u16string& pattern) { // @5
        for (int start = 0; start < int(text.size()) - int(pattern.size()) + 1; ++start) { // @6
            int matched = 0; // @7
            while (matched < int(pattern.size()) && text[start + matched] == pattern[matched]) { // @8
                matched += 1; // @9
            }
            if (matched == int(pattern.size())) { // @11
                return start; // @12
            }
        }
        return -1; // @15
    }
};
%%
auto text = in.text();
auto pattern = in.text();
in.check(0 <= int(text.size()) && int(text.size()) <= 128, "text 长度应在 0 到 128 之间。"s);
in.check(0 <= int(pattern.size()) && int(pattern.size()) <= 64, "pattern 长度应在 0 到 64 之间。"s);
return s.strStr(text, pattern);
