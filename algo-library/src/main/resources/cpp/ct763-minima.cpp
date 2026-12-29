class Solution {
public:
    int minCostII(const vector<vector<int>>& costs) { // @5
        int n = int(costs.size()); // @6
        int k = int(costs[0].size()); // @7
        int first = 0; // @8
        int second = 0; // @9
        int color = -1; // @10
        for (int i = 0; i < n; ++i) { // @11
            int low = 1000000; // @12
            int next = 1000000; // @13
            int id = -1; // @14
            for (int j = 0; j < k; ++j) { // @15
                int prev = j == color ? second : first; // @16
                int value = prev + costs[i][j]; // @17
                if (value < low) { // @18
                    next = low; // @19
                    low = value; // @20
                    id = j; // @21
                } else { // @22
                    next = min(next, value); // @23
                }
            }
            first = low; // @26
            second = next; // @27
            color = id; // @28
        }
        return first; // @30
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,16);
in.range(int(a[0].size()),1,12);
for(const auto& row:a) for(int v:row) in.range(v,1,1000);
in.check(a.size()==1||a[0].size()>=2,"多栋房屋至少需要两种颜色。");
return s.minCostII(a);
