class Solution {
public:
    int minDeletionSize(const vector<string>& strs) { // @5
        int m = int(strs.size()); // @6
        int n = int(strs[0].size()); // @7
        int best = n; // @8
        for (int mask = 1; mask < (1 << n); ++mask) { // @9
            bool ok = true; // @10
            for (int r = 0; r < m; ++r) { // @11
                const string& w = strs[r]; // @12
                int prev = -1; // @13
                for (int j = 0; j < n; ++j) { // @14
                    if ((mask & (1 << j)) != 0) { // @15
                        if (prev >= 0 && w[prev] > w[j]) { // @16
                            ok = false; // @17
                            break; // @18
                        }
                        prev = j; // @20
                    }
                }
                if (!ok) { // @23
                    break; // @24
                }
            }
            if (ok) { // @27
                int keep = popcount(unsigned(mask)); // @28
                best = min(best, n - keep); // @29
            }
        }
        return best; // @32
    }
};
%%
auto a=in.words(); in.range(int(a.size()),1,8);
for(const auto& w:a) { in.range(int(w.size()),1,9); for(char ch:w) in.check(ch>='a' && ch<='z',"请检查单词字符。"); }
for(const auto& w:a) in.check(w.size()==a[0].size(),"各行应等长。");
return s.minDeletionSize(a);
