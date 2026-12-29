class Solution {
public:
    int countRoutes(const vector<int>& locations, int start, int finish, int fuel) { // @5
        int n = int(locations.size()); // @6
        int mod = 1000000007; // @7
        vector<vector<int>> dp(fuel + 1, vector<int>(n)); // @8
        for (int f = 0; f <= fuel; ++f) { // @9
            for (int i = 0; i < n; ++i) { // @10
                int ways = i == finish ? 1 : 0; // @11
                for (int j = 0; j < n; ++j) { // @12
                    int cost = abs(locations[i] - locations[j]); // @13
                    if (j != i && cost <= f) { // @14
                        ways = (ways + dp[f - cost][j]) % mod; // @15
                    }
                }
                dp[f][i] = ways; // @18
            }
        }
        return dp[fuel][start]; // @21
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),2,20);
for(int z:a) in.range(z,1,1000000000);
int b=in.range(in.num(),0,19);
int c=in.range(in.num(),0,19);
int d=in.range(in.num(),0,200);
in.range(b,0,int(a.size())-1); in.range(c,0,int(a.size())-1); in.check(set<int>(a.begin(),a.end()).size()==a.size(),"元素不能重复。");
return s.countRoutes(a, b, c, d);
