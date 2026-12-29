class Solution {
public:
    vector<int> findAnagrams(const u16string& text, const u16string& pattern) { // @5
        unordered_map<char16_t, int> need = unordered_map<char16_t, int>(); // @6
        for (char16_t ch : pattern) { // @7
            need[ch] = (need.contains(ch) ? need.at(ch) : 0) + 1; // @8
        }
        vector<int> ans = vector<int>(); // @10
        int left = 0; // @11
        for (int right = 0; right < int(text.size()); ++right) { // @12
            char16_t key = text[right]; // @13
            need[key] = (need.contains(key) ? need.at(key) : 0) - 1; // @14
            while (need[key] < 0) { // @15
                char16_t old = text[left]; // @16
                need[old] += 1; // @17
                left += 1; // @18
            }
            if (right - left + 1 == int(pattern.size())) { // @20
                ans.push_back(left); // @21
            }
        }
        return ans; // @24
    }
};
%%
auto text = in.text();
auto pattern = in.text();
in.check(0 <= int(text.size()) && int(text.size()) <= 128, "text 长度应在 0 到 128 之间。"s);
in.check(1 <= int(pattern.size()) && int(pattern.size()) <= 128, "pattern 长度应在 1 到 128 之间。"s);
return s.findAnagrams(text, pattern);
