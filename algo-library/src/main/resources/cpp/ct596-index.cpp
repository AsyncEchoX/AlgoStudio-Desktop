class Solution {
public:
    int maxProduct(const vector<string>& words) { // @5
        int n = int(words.size()); // @6
        int best = 0; // @7
        vector<vector<int>> lists(26, vector<int>(n)); // @8
        vector<int> size(26); // @9
        vector<int> last(26); // @10
        for (int i = 0; i < n; ++i) { // @11
            for (int k = 0; k < int(words[i].size()); ++k) { // @12
                int c = words[i][k] - 'a'; // @13
                if (last[c] != i + 1) { // @14
                    lists[c][size[c]] = i; // @15
                    ++size[c]; // @16
                    last[c] = i + 1; // @17
                }
            }
        }
        for (int i = 0; i < n; ++i) { // @21
            vector<int> blocked(n); // @22
            vector<int> seen(26); // @23
            for (int k = 0; k < int(words[i].size()); ++k) { // @24
                int c = words[i][k] - 'a'; // @25
                if (seen[c] == 0) { // @26
                    seen[c] = 1; // @27
                    for (int j = 0; j < size[c]; ++j) { // @28
                        blocked[lists[c][j]] = 1; // @29
                    }
                }
            }
            for (int j = i + 1; j < n; ++j) { // @33
                if (blocked[j] == 0) { // @34
                    int product = int(words[i].size() * words[j].size()); // @35
                    best = max(best, product); // @36
                }
            }
        }
        return best; // @40
    }
};
%%
auto a=in.words();
in.range(int(a.size()),2,12);
for(const auto& w:a){
    in.range(int(w.size()),1,12);
    for(char c:w) in.check(c>='a' && c<='z',"只允许小写字母。");
}
return s.maxProduct(a);
