class Solution {
public:
    bool lemonadeChange(const vector<int>& bills) { // @5
        int n = int(bills.size()); // @6
        vector<vector<int>> dp(n + 1, vector<int>(n + 1)); // @7
        dp[0][0] = 1; // @8
        for (int i = 0; i < n; ++i) { // @9
            vector<vector<int>> next(n + 1, vector<int>(n + 1)); // @10
            bool ok = false; // @11
            for (int f = 0; f <= i; ++f) { // @12
                for (int h = 0; h <= i; ++h) { // @13
                    if (dp[f][h] == 1) { // @14
                        if (bills[i] == 5) { // @15
                            next[f + 1][h] = 1; // @16
                            ok = true; // @17
                        }
                        if (bills[i] == 10 && f >= 1) { // @19
                            next[f - 1][h + 1] = 1; // @20
                            ok = true; // @21
                        }
                        if (bills[i] == 20 && f >= 3) { // @23
                            next[f - 3][h] = 1; // @24
                            ok = true; // @25
                        }
                        if (bills[i] == 20 && f >= 1 && h >= 1) { // @27
                            next[f - 1][h - 1] = 1; // @28
                            ok = true; // @29
                        }
                    }
                }
            }
            if (ok == false) { // @34
                return false; // @35
            }
            dp = next; // @37
        }
        return true; // @39
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,32);
for(int x:a) in.check(x==5||x==10||x==20,"面额必须为五、十或二十。");
return s.lemonadeChange(a);
