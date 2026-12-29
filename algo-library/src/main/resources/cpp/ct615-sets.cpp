class Solution {
public:
    int findMaxForm(const vector<string>& strs, int m, int n) { // @5
        int length = int(strs.size()); // @6
        vector<int> zeros(length); // @7
        vector<int> ones(length); // @8
        for (int i = 0; i < length; ++i) { // @9
            const string& w = strs[i]; // @10
            for (int j = 0; j < int(w.size()); ++j) { // @11
                if (w[j] == '0') { // @12
                    ++zeros[i]; // @13
                } else { // @14
                    ++ones[i]; // @15
                }
            }
        }
        int best = 0; // @19
        for (int mask = 0; mask < (1 << length); ++mask) { // @20
            int z = 0; // @21
            int o = 0; // @22
            for (int i = 0; i < length; ++i) { // @23
                if ((mask & (1 << i)) != 0) { // @24
                    z += zeros[i]; // @25
                    o += ones[i]; // @26
                }
            }
            bool fits = z <= m && o <= n; // @29
            if (fits) { // @30
                best = max(best, popcount(unsigned(mask))); // @31
            }
        }
        return best; // @34
    }
};
%%
auto a=in.words(); in.range(int(a.size()),1,9);
for(const auto& w:a) { in.range(int(w.size()),1,10); for(char ch:w) in.check(string("01").find(ch)!=string::npos,"请检查单词字符。"); }
int b=in.range(in.num(),1,15);
int c=in.range(in.num(),1,15);
return s.findMaxForm(a, b, c);
