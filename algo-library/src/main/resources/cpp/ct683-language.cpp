class Solution {
public:
    bool isScramble(const string& s1, const string& s2) { // @5
        int n = int(s1.size()); // @6
        int stride = n + 1; // @7
        vector<unordered_set<string>> sets; // @8
        for (int k = 0; k < n * stride; ++k) { // @9
            sets.emplace_back(); // @10
        }
        for (int i = 0; i < n; ++i) { // @12
            sets[i * stride + 1].insert(s1.substr(i, 1)); // @13
        }
        for (int w = 2; w <= n; ++w) { // @15
            for (int i = 0; i <= n - w; ++i) { // @16
                int key = i * stride + w; // @17
                for (int p = 1; p < w; ++p) { // @18
                    int left = i * stride + p; // @19
                    int right = (i + p) * stride + w - p; // @20
                    for (const auto& a : sets[left]) { // @21
                        for (const auto& b : sets[right]) { // @22
                            sets[key].insert(a + b); // @23
                            sets[key].insert(b + a); // @24
                        }
                    }
                }
                int size = int(sets[key].size()); // @28
            }
        }
        return sets[n].count(s2) > 0; // @31
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,7);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,7);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
in.check(a.size()==b.size(),"两个字符串应等长。");
return s.isScramble(a, b);
