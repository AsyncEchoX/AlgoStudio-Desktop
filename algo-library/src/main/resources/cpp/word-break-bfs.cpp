class Solution {
public:
    bool wordBreak(const string& s, const vector<string>& words) { // @5
        int n = int(s.size()); // @6
        vector<bool> ok(n + 1); // @7
        ok[0] = true; // @8
        deque<int> q; // @9
        q.push_back(0); // @10
        while (!q.empty()) { // @11
            int i = q.front(); q.pop_front(); // @12
            if (i == n) { // @13
                return true; // @14
            }
            for (int k = 0; k < int(words.size()); k++) { // @16
                const string& word = words[k]; // @17
                int j = i + int(word.size()); // @18
                if (j <= n && !ok[j] && s.compare(i, word.size(), word) == 0) { // @19
                    ok[j] = true; // @20
                    q.push_back(j); // @21
                }
            }
        }
        return ok[n]; // @25
    }
};
%%
auto text = in.line();
auto words = in.words();
auto lower = [](char c) { return c >= 'a' && c <= 'z'; };
in.check(text.size() <= 40 && all_of(text.begin(), text.end(), lower) && words.size() <= 16, "目标最多 40 个小写字母，字典最多 16 个词");
for (const auto& w : words) in.check(!w.empty() && w.size() <= 20 && all_of(w.begin(), w.end(), lower), "字典词需要 1～20 个小写字母");
return s.wordBreak(text, words);
