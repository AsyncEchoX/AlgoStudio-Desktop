class Solution {
public:
    string longestWord(const vector<string>& words) { // @5
        unordered_set<string> lexicon(words.begin(), words.end()); // @6
        string best; // @7
        for (int i = 0; i < int(words.size()); ++i) { // @8
            const string& w = words[i]; // @9
            int n = int(w.size()); // @10
            vector<int> ok(n + 1); // @11
            ok[0] = true; // @12
            for (int end = 1; end <= n; ++end) { // @13
                for (int start = 0; start < end; ++start) { // @14
                    if (ok[start] && end - start < n) { // @15
                        string part = w.substr(start, end - start); // @16
                        if (lexicon.contains(part)) { // @17
                            ok[end] = true; // @18
                            break; // @19
                        }
                    }
                }
            }
            if (ok[n]) { // @24
                if (n > int(best.size()) || (n == int(best.size()) && w < best)) { // @25
                    best = w; // @26
                }
            }
        }
        return best; // @30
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
