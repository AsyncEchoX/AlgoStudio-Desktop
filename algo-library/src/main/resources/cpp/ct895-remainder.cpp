class Solution {
public:
    int minDays(int n) { // @5
        int days = 0; // @6
        set<int> values; // @7
        int a = n; // @8
        while (a > 1) { // @9
            int b = a; // @10
            while (b > 1) { // @11
                values.insert(b); // @12
                b /= 3; // @13
            }
            a /= 2; // @15
        }
        unordered_map<int, int> dp; // @17
        dp[0] = 0; // @18
        dp[1] = 1; // @19
        for (int x : values) { // @20
            int two = x % 2 + 1 + dp.at(x / 2); // @21
            int three = x; // @22
            if (x >= 3) { // @23
                three = x % 3 + 1 + dp.at(x / 3); // @24
            }
            days = min(two, three); // @26
            dp[x] = days; // @27
        }
        return dp.at(n); // @29
    }
};
%%
int a=in.range(in.num(),1,2000000000);
return s.minDays(a);
