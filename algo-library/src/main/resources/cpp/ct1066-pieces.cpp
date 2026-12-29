class Solution {
public:
    vector<string> findAllConcatenatedWordsInADict(const vector<string>& words) { // @5
        int n = int(words.size()); // @6
        vector<string> ans; // @7
        unordered_set<string> dict(words.begin(), words.end()); // @8
        for (int i = 0; i < n; ++i) { // @9
            string word = words[i]; // @10
            int m = int(word.size()); // @11
            vector<int> dp(m + 1); // @12
            for (int r = 1; r <= m; ++r) { // @13
                dp[r] = -1; // @14
                for (int l = 0; l < r; ++l) { // @15
                    if (dp[l] >= 0) { // @16
                        string part = word.substr(l, r - l); // @17
                        if (dict.count(part)) { // @18
                            dp[r] = max(dp[r], dp[l] + 1); // @19
                        }
                    }
                }
            }
            if (dp[m] >= 2) { // @24
                ans.push_back(word); // @25
            }
        }
        sort(ans.begin(), ans.end()); // @28
        return ans; // @29
    }
};
%%
auto a=in.words(); in.range(int(a.size()),1,32);
for(const auto& w:a) { in.range(int(w.size()),1,16); for(char ch:w) in.check(ch>='a' && ch<='z',"请检查单词字符。"); }
in.check(set<string>(a.begin(),a.end()).size()==a.size(),"元素不能重复。");
return s.findAllConcatenatedWordsInADict(a);
