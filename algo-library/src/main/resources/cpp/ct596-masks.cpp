class Solution {
public:
    int maxProduct(const vector<string>& words) { // @5
        int n = int(words.size()); // @6
        int best = 0; // @7
        vector<int> mask(n); // @8
        for (int i = 0; i < n; ++i) { // @9
            for (int k = 0; k < int(words[i].size()); ++k) { // @10
                int letter = words[i][k] - 'a'; // @11
                mask[i] |= 1 << letter; // @12
            }
        }
        for (int i = 0; i < n; ++i) { // @15
            for (int j = i + 1; j < n; ++j) { // @16
                if ((mask[i] & mask[j]) == 0) { // @17
                    int product = int(words[i].size() * words[j].size()); // @18
                    best = max(best, product); // @19
                }
            }
        }
        return best; // @23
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
