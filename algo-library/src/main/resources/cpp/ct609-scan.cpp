class Solution {
public:
    int numMatchingSubseq(const string& text, const vector<string>& words) { // @5
        int n = int(text.size()); // @6
        int total = 0; // @7
        for (const auto& word : words) { // @8
            int matched = 0; // @9
            int size = int(word.size()); // @10
            for (int i = 0; i < n; ++i) { // @11
                if (matched < size && text[i] == word[matched]) { // @12
                    matched += 1; // @13
                }
            }
            if (matched == size) { // @16
                total += 1; // @17
            }
        }
        return total; // @20
    }
};
%%
auto t = in.line(); auto w = in.words();
in.check(regex_match(t, regex("[a-z]{1,40}")) && !w.empty() && w.size() <= 16,"需要小写串和单词表。");
for(const auto& x : w) in.check(regex_match(x, regex("[a-z]{1,12}")), "需要小写单词。");
return s.numMatchingSubseq(t,w);
