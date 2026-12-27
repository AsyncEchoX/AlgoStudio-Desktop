class Solution {
public:
    template<class Char> // 同一套算法可处理普通 string 或按 UTF-16 索引的 u16string
    int lengthOfLongestSubstring(const basic_string<Char>& s) { // @5
        unordered_map<Char, int> last; // @6
        int left = 0, best = 0; // @7
        for (int right = 0; right < int(s.size()); ++right) { // @8
            Char c = s[right]; // @9
            int old = last.contains(c) ? last[c] : -1; // @10 读取旧位置，用 -1 表示此前从未出现
            left = max(left, old + 1); // @11
            last[c] = right; // @12
            best = max(best, right - left + 1); // @13
        }
        return best; // @15
    }
};
%%
auto text = in.text();
in.check(text.size() <= 128, "最多 128 个 UTF-16 单元");
return s.lengthOfLongestSubstring(text);
