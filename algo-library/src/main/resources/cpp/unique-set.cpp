class Solution {
public:
    int lengthOfLongestSubstring(const u16string& s) { // @5
        unordered_set<char16_t> seen; // @6
        int left = 0, best = 0; // @7
        for (int right = 0; right < int(s.size()); right++) { // @8
            char16_t ch = s[right]; // @9
            while (seen.count(ch)) { // @10
                seen.erase(s[left]); // @11
                left++; // @12
            }
            seen.insert(ch); // @14
            best = max(best, right - left + 1); // @15
        }
        return best; // @17
    }
};
%%
auto text = in.text();
in.check(text.size() <= 128, "最多 128 个 UTF-16 单元");
return s.lengthOfLongestSubstring(text);
