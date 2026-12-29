class Solution {
public:
    string longestWord(const vector<string>& words) { // @5
        unordered_set<string> lexicon(words.begin(), words.end()); // @6
        string best; // @7
        for (int i = 0; i < int(words.size()); ++i) { // @8
            const string& w = words[i]; // @9
            int n = int(w.size()); // @10
            bool found = false; // @11
            for (int mask = 1; mask < (1 << (n - 1)); ++mask) { // @12
                int start = 0; // @13
                bool valid = true; // @14
                for (int end = 1; end <= n; ++end) { // @15
                    if (end == n || (mask & (1 << (end - 1))) != 0) { // @16
                        string part = w.substr(start, end - start); // @17
                        if (!lexicon.contains(part)) { // @18
                            valid = false; // @19
                            break; // @20
                        }
                        start = end; // @22
                    }
                }
                if (valid) { // @25
                    found = true; // @26
                    break; // @27
                }
            }
            if (found) { // @30
                if (n > int(best.size()) || (n == int(best.size()) && w < best)) { // @31
                    best = w; // @32
                }
            }
        }
        return best; // @36
    }
};
%%
auto a=in.words();
in.range(int(a.size()),1,10);
for(const auto& w:a) {
    in.range(int(w.size()),1,8);
    for(char c:w) in.check(c>='a' && c<='z',"仅允许小写字母。");
}
return s.longestWord(a);
