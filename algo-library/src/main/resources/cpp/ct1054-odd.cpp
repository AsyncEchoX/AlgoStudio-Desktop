class Solution {
public:
    int longestAwesome(const string& s) { // @5
        int n = int(s.size()); // @6
        int best = 0; // @7
        for (int l = 0; l < n; ++l) { // @8
            vector<int> count(10); // @9
            int odd = 0; // @10
            for (int r = l; r < n; ++r) { // @11
                int x = s[r] - '0'; // @12
                ++count[x]; // @13
                if (count[x] % 2 == 1) { // @14
                    ++odd; // @15
                } else { // @16
                    --odd; // @17
                }
                if (odd <= 1) { // @19
                    best = max(best, r - l + 1); // @20
                }
            }
        }
        return best; // @24
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,120);
for(char ch:a) in.check(string("0123456789").find(ch)!=string::npos,"请检查字符串字符。");
return s.longestAwesome(a);
