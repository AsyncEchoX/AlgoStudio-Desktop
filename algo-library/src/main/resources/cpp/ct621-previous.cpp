class Solution {
public:
    bool wordPattern(const string& pattern, const vector<string>& words) { // @5
        int n = int(pattern.size()); // @6
        if (int(words.size()) != n) { // @7
            return false; // @8
        }
        unordered_map<char,int> letters; // @10
        unordered_map<string,int> terms; // @11
        for (int i = 0; i < n; ++i) { // @12
            char ch = pattern[i]; // @13
            int a = letters.contains(ch) ? letters[ch] : -1; // @14
            int b = terms.contains(words[i]) ? terms[words[i]] : -1; // @15
            if (a != b) { // @16
                return false; // @17
            }
            letters[ch] = i; // @19
            terms[words[i]] = i; // @20
        }
        return true; // @22
    }
};
%%
auto t = in.line(); auto w = in.words();
in.check(regex_match(t, regex("[a-z]{1,40}")) && !w.empty() && w.size() <= 16,"需要小写串和单词表。");
for(const auto& x : w) in.check(regex_match(x, regex("[a-z]{1,12}")), "需要小写单词。");
return s.wordPattern(t,w);
