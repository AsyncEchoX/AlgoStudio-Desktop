class Solution {
public:
    bool wordBreak(const string& s, const vector<string>& words) { // @5
        int n = int(s.size()); // @6
        vector<bool> ok(n + 1); // @7
        ok[0] = true; // @8
        vector<vector<int>> next; // @9
        vector<bool> end; // @10
        next.emplace_back(26, 0); // @11
        end.push_back(false); // @12
        for (const string& word : words) { // @13
            int u = 0; // @14
            for (int j = 0; j < int(word.size()); j++) { // @15
                int c = word[j] - 'a'; // @16
                if (next[u][c] == 0) { // @17
                    next[u][c] = int(next.size()); // @18
                    next.emplace_back(26, 0); // @19
                    end.push_back(false); // @20
                }
                u = next[u][c]; // @22
            }
            end[u] = true; // @24
        }
        for (int i = 0; i < n; i++) { // @26
            if (!ok[i]) { // @27
                continue; // @28
            }
            int u = 0; // @30
            for (int j = i; j < n; j++) { // @31
                u = next[u][s[j] - 'a']; // @32
                if (u == 0) { // @33
                    break; // @34
                }
                if (end[u]) { // @36
                    ok[j + 1] = true; // @37
                }
            }
        }
        return ok[n]; // @41
    }
};
%%
auto text = in.line();
auto words = in.words();
auto lower = [](char c) { return c >= 'a' && c <= 'z'; };
in.check(text.size() <= 40 && all_of(text.begin(), text.end(), lower) && words.size() <= 16, "目标最多 40 个小写字母，字典最多 16 个词");
for (const auto& w : words) in.check(!w.empty() && w.size() <= 20 && all_of(w.begin(), w.end(), lower), "字典词需要 1～20 个小写字母");
return s.wordBreak(text, words);
