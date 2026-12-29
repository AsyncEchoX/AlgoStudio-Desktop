class Solution {
public:
    int lengthOfLongestSubstringTwoDistinct(const u16string& text) { // @5
        unordered_map<char16_t, int> freq = unordered_map<char16_t, int>(); // @6
        int left = 0; // @7
        int best = 0; // @8
        for (int right = 0; right < int(text.size()); ++right) { // @9
            char16_t ch = text[right]; // @10
            freq[ch] = (freq.contains(ch) ? freq.at(ch) : 0) + 1; // @11
            while (int(freq.size()) > 2) { // @12
                char16_t drop = text[left]; // @13
                freq[drop] -= 1; // @14
                if (freq[drop] == 0) { // @15
                    freq.erase(drop); // @16
                }
                left += 1; // @18
            }
            best = std::max(best, right - left + 1); // @20
        }
        return best; // @22
    }
};
%%
auto text = in.text();
in.check(0 <= int(text.size()) && int(text.size()) <= 60, "text 长度应在 0 到 60 之间。"s);
return s.lengthOfLongestSubstringTwoDistinct(text);
