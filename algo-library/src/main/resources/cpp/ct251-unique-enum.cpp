class Solution {
public:
    int lengthOfLongestSubstring(const u16string& s) { // @5
        int best = 0; // @6
        for (int i = 0; i < int(s.size()); i++) { // @7
            unordered_set<char16_t> seen; // @8
            for (int j = i; j < int(s.size()); j++) { // @9
                char16_t ch = s[j]; // @10
                if (!seen.insert(ch).second) break; // @11
                best = max(best, j - i + 1); // @12
            }
        }
        return best; // @15
    }
};
%%
auto text = in.text();
in.check(text.size() <= 128, "最多 128 个 UTF-16 单元");
return s.lengthOfLongestSubstring(text);
