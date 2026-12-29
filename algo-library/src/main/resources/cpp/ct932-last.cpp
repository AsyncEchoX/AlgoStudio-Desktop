class Solution {
public:
    int minHeightShelves(const vector<vector<int>>& books, int shelfWidth) { // @5
        int n = int(books.size()); // @6
        int inf = 1000000000; // @7
        vector<int> dp(n + 1); // @8
        for (int i = 1; i <= n; ++i) { // @9
            dp[i] = inf; // @10
            int width = 0; // @11
            int height = 0; // @12
            for (int j = i - 1; j >= 0; --j) { // @13
                width += books[j][0]; // @14
                if (width > shelfWidth) { // @15
                    break; // @16
                }
                height = max(height, books[j][1]); // @18
                dp[i] = min(dp[i], dp[j] + height); // @19
            }
        }
        return dp[n]; // @22
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,12);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,1,1000);
int k=in.range(in.num(),1,1000);
for(const auto& row:a) in.check(row[0]<=k,"单本书过厚。");
return s.minHeightShelves(a, k);
