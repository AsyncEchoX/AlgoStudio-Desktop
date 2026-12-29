class Solution {
public:
    int lengthOfLongestSubstringTwoDistinct(const u16string& text) { // @5
        if (int(text.size()) == 0) { // @6
            return 0; // @7
        }
        char16_t last = text[0]; // @9
        char16_t other = last; // @10
        int run = 0; // @11
        int size = 0; // @12
        int best = 0; // @13
        for (char16_t ch : text) { // @14
            if (ch == last || ch == other) { // @15
                size += 1; // @16
            } else { // @17
                size = run + 1; // @18
            }
            if (ch == last) { // @20
                run += 1; // @21
            } else { // @22
                other = last; // @23
                last = ch; // @24
                run = 1; // @25
            }
            best = std::max(best, size); // @27
        }
        return best; // @29
    }
};
%%
auto text = in.text();
in.check(0 <= int(text.size()) && int(text.size()) <= 60, "text 长度应在 0 到 60 之间。"s);
return s.lengthOfLongestSubstringTwoDistinct(text);
