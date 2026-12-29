class Solution {
public:
    int twoCitySchedCost(const vector<vector<int>>& costs) { // @5
        int n = int(costs.size()); // @6
        int half = n / 2; // @7
        vector<int> delta(n); // @8
        int total = 0; // @9
        for (int i = 0; i < n; ++i) { // @10
            total += costs[i][1]; // @11
            delta[i] = costs[i][0] - costs[i][1]; // @12
        }
        sort(delta.begin(), delta.end()); // @14
        for (int i = 0; i < half; ++i) { // @15
            total += delta[i]; // @16
        }
        return total; // @18
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,32);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,1,1000);
in.check(a.size()%2==0,"人数为偶数。"); return s.twoCitySchedCost(a);
