class Solution {
public:
    int longestAwesome(const string& s) { // @5
        int n = int(s.size()); // @6
        vector<int> first(1024); // @7
        for (int k = 1; k < 1024; ++k) { // @8
            first[k] = n + 1; // @9
        }
        int mask = 0; // @11
        int best = 0; // @12
        for (int i = 0; i < n; ++i) { // @13
            int x = s[i] - '0'; // @14
            mask ^= 1 << x; // @15
            best = max(best, i + 1 - first[mask]); // @16
            for (int d = 0; d < 10; ++d) { // @17
                int other = mask ^ (1 << d); // @18
                best = max(best, i + 1 - first[other]); // @19
            }
            first[mask] = min(first[mask], i + 1); // @21
        }
        return best; // @23
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,120);
for(char ch:a) in.check(string("0123456789").find(ch)!=string::npos,"请检查字符串字符。");
return s.longestAwesome(a);
