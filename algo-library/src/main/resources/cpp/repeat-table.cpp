class Solution {
public:
    int findLength(vector<int>& a, vector<int>& b) { // @5
        int m = int(a.size()), n = int(b.size()); // @6
        int best = 0; // @7
        vector<int> dp(n + 1); // @8
        for (int i = 1; i <= m; i++) { // @9
            for (int j = n; j >= 1; j--) { // @10
                dp[j] = a[i - 1] == b[j - 1] ? dp[j - 1] + 1 : 0; // @11
                if (dp[j] > best) { // @12
                    best = dp[j]; // @13
                }
            }
        }
        return best; // @17
    }
};
%%
auto a=in.ints(), b=in.ints();
for(const auto& x:{a,b}){in.check(x.size()<=64,"每行最多 64 项");for(int v:x)in.range(v,0,100);}
return s.findLength(a,b);
