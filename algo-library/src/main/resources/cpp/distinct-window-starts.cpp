class Solution {
public:
    int lengthOfLongestSubstringKDistinct(const u16string& text, int k) { // @5
        int best = 0; // @6
        for (int left = 0; left < int(text.size()); ++left) { // @7
            unordered_set<char16_t> seen = unordered_set<char16_t>(); // @8
            for (int right = left; right < int(text.size()); ++right) { // @9
                seen.insert(text[right]); // @10
                if (int(seen.size()) > k) { // @11
                    break; // @12
                }
                best = std::max(best, right - left + 1); // @14
            }
        }
        return best; // @17
    }
};
%%
auto text = in.text();
auto k = in.num();
in.check(0 <= int(text.size()) && int(text.size()) <= 48, "text 长度应在 0 到 48 之间。"s);
in.check(0 <= k && k <= 100, "k 取值为 0 至 100。"s);
return s.lengthOfLongestSubstringKDistinct(text, k);
