class Solution {
public:
    int findLongestChain(const vector<vector<int>>& pairs) { // @5
        int n = int(pairs.size()); // @6
        vector<vector<int>> a = pairs; // @7
        stable_sort(a.begin(), a.end(), [](const auto& x, const auto& y) { return x[1] < y[1]; }); // @8
        int end = -1001; // @9
        int count = 0; // @10
        for (int i = 0; i < n; ++i) { // @11
            if (a[i][0] > end) { // @12
                end = a[i][1]; // @13
                ++count; // @14
            }
        }
        return count; // @17
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,40);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,-1000,1000);
for(auto& row:a) in.check(row[0]<row[1],"数对必须严格递增。");
return s.findLongestChain(a);
