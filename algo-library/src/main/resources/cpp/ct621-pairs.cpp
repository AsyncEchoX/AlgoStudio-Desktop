class Solution {
public:
    bool wordPattern(const string& pattern, const vector<string>& words) { // @5
        int n = int(pattern.size()); // @6
        if (int(words.size()) != n) { // @7
            return false; // @8
        }
        for (int i = 0; i < n; ++i) { // @10
            for (int j = 0; j < i; ++j) { // @11
                bool sameLetter = pattern[i] == pattern[j]; // @12
                bool sameWord = words[i] == words[j]; // @13
                if (sameLetter != sameWord) { // @14
                    return false; // @15
                }
            }
        }
        return true; // @19
    }
};
%%
auto t = in.line(); auto w = in.words();
in.check(regex_match(t, regex("[a-z]{1,40}")) && !w.empty() && w.size() <= 16,"需要小写串和单词表。");
for(const auto& x : w) in.check(regex_match(x, regex("[a-z]{1,12}")), "需要小写单词。");
return s.wordPattern(t,w);
