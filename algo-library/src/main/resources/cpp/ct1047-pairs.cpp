class Solution {
public:
    int minDeletionSize(const vector<string>& strs) { // @5
        int n = int(strs.size()); // @6
        int m = int(strs[0].size()); // @7
        vector<int> fixed(n); // @8
        int removed = 0; // @9
        for (int j = 0; j < m; ++j) { // @10
            bool bad = false; // @11
            for (int i = 1; i < n; ++i) { // @12
                if (fixed[i] == 0 && strs[i - 1][j] > strs[i][j]) { // @13
                    bad = true; // @14
                }
            }
            if (bad) { // @17
                ++removed; // @18
            } else { // @19
                for (int i = 1; i < n; ++i) { // @20
                    if (strs[i - 1][j] < strs[i][j]) { // @21
                        fixed[i] = 1; // @22
                    }
                }
            }
        }
        return removed; // @27
    }
};
%%
auto a=in.words(); in.range(int(a.size()),1,24);
for(const auto& w:a) { in.range(int(w.size()),1,10); for(char ch:w) in.check(ch>='a' && ch<='z',"请检查单词字符。"); }
for(auto& w:a) in.check(w.size()==a[0].size(),"请保持单词等长。");
return s.minDeletionSize(a);
