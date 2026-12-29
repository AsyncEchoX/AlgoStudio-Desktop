class Solution {
public:
    int balancedString(const string& s) { // @5
        int n = int(s.size()); // @6
        string letters = "QWER"; // @7
        int quota = n / 4; // @8
        vector<vector<int>> prefix(4, vector<int>(n + 1)); // @9
        for (int c = 0; c < 4; ++c) { // @10
            for (int i = 0; i < n; ++i) { // @11
                prefix[c][i + 1] = prefix[c][i]; // @12
                if (s[i] == letters[c]) { // @13
                    ++prefix[c][i + 1]; // @14
                }
            }
        }
        int lo = 0; // @18
        int hi = n; // @19
        while (lo < hi) { // @20
            int mid = (lo + hi) / 2; // @21
            bool ok = false; // @22
            for (int l = 0; l <= n - mid; ++l) { // @23
                int r = l + mid; // @24
                bool fits = true; // @25
                for (int c = 0; c < 4; ++c) { // @26
                    int outside = prefix[c][n] - prefix[c][r] + prefix[c][l]; // @27
                    if (outside > quota) { // @28
                        fits = false; // @29
                    }
                }
                if (fits) { // @32
                    ok = true; // @33
                    break; // @34
                }
            }
            if (ok) { // @37
                hi = mid; // @38
            } else { // @39
                lo = mid + 1; // @40
            }
        }
        return lo; // @43
    }
};
%%
auto a=in.line(); in.range(int(a.size()),4,64);
for(char ch:a) in.check(string("QWER").find(ch)!=string::npos,"请检查字符串字符。");
in.check(a.size()%4==0,"长度必须是四的倍数。");
return s.balancedString(a);
