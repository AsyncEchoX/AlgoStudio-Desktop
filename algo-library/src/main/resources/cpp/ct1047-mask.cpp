class Solution {
public:
    int minDeletionSize(const vector<string>& strs) { // @5
        int n = int(strs.size()); // @6
        int m = int(strs[0].size()); // @7
        int size = 1 << m; // @8
        int best = m; // @9
        for (int mask = 0; mask < size; ++mask) { // @10
            bool ok = true; // @11
            for (int i = 1; i < n; ++i) { // @12
                int order = 0; // @13
                for (int j = 0; j < m; ++j) { // @14
                    if (order == 0 && (mask & (1 << j)) != 0) { // @15
                        order = strs[i - 1][j] - strs[i][j]; // @16
                    }
                }
                if (order > 0) { // @19
                    ok = false; // @20
                }
            }
            if (ok) { // @23
                int kept = __builtin_popcount(mask); // @24
                best = min(best, m - kept); // @25
            }
        }
        return best; // @28
    }
};
%%
auto a=in.words(); in.range(int(a.size()),1,24);
for(const auto& w:a) { in.range(int(w.size()),1,10); for(char ch:w) in.check(ch>='a' && ch<='z',"请检查单词字符。"); }
for(auto& w:a) in.check(w.size()==a[0].size(),"请保持单词等长。");
return s.minDeletionSize(a);
