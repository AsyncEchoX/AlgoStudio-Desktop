class Solution {
public:
    bool wordBreak(const string& s, const vector<string>& wordDict) { // @5
        int n = int(s.size()); // @6
        vector<char> dp(n + 1, false); // @7
        vector<int> prev(n + 1, 0); // @8
        dp[0] = true; // @9
        for (int i = 1; i <= n; ++i) { // @10
            for (const string& w : wordDict) { // @11
                int j = i - int(w.size()); // @12 先转为有符号长度，词过长时得到负下标
                if (j < 0) continue; // @13
                if (dp[j] && s.compare(j, w.size(), w) == 0) { // @14 前缀可拆，且从 j 起的 w.size() 个字符完全等于 w
                    dp[i] = true; // @15
                    prev[i] = j; // @16
                    break; // @17
                }
            }
        }
        vector<string> parts; // @21
        if (dp[n]) { // @22
            for (int i = n; i > 0; i = prev[i]) { // @23
                parts.push_back(s.substr(prev[i], i - prev[i])); // @24 substr 传入的是起点和片段长度
            }
            reverse(parts.begin(), parts.end()); // @26
        }
        return dp[n]; // @28
    }
};
%%
auto text = in.line();
auto words = in.words();
auto lower = [](char c) { return c >= 'a' && c <= 'z'; };
in.check(text.size() <= 40 && all_of(text.begin(), text.end(), lower) && words.size() <= 16, "目标最多 40 个小写字母，字典最多 16 个词");
for (const auto& w : words) in.check(!w.empty() && w.size() <= 20 && all_of(w.begin(), w.end(), lower), "字典词需要 1～20 个小写字母");
return s.wordBreak(text, words);
