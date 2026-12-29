class Solution {
public:
    int longestSubstring(const string& text, int k) { // @5
        int best = 0; // @6
        for (int kinds = 1; kinds < std::min(26, int(text.size()) / k) + 1; ++kinds) { // @7
            vector<int> count = vector<int>(26); // @8
            int left = 0; // @9
            int distinct = 0; // @10
            int ready = 0; // @11
            for (int right = 0; right < int(text.size()); ++right) { // @12
                int idx = text[right] - 'a'; // @13
                count[idx] += 1; // @14
                if (count[idx] == 1) { // @15
                    distinct += 1; // @16
                }
                if (count[idx] == k) { // @18
                    ready += 1; // @19
                }
                while (distinct > kinds) { // @21
                    int remove = text[left] - 'a'; // @22
                    if (count[remove] == k) { // @23
                        ready -= 1; // @24
                    }
                    count[remove] -= 1; // @26
                    if (count[remove] == 0) { // @27
                        distinct -= 1; // @28
                    }
                    left += 1; // @30
                }
                if (ready == kinds) { // @32
                    best = std::max(best, right - left + 1); // @33
                }
            }
        }
        return best; // @37
    }
};
%%
auto text = in.line();
auto k = in.num();
in.check(0 <= int(text.size()) && int(text.size()) <= 36, "text 长度应在 0 到 36 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(1 <= k && k <= 1000, "k 取值为 1 至 1000。"s);
return s.longestSubstring(text, k);
