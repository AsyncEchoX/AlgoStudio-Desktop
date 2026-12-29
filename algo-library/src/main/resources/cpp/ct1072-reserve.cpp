class Solution {
public:
    int minimumEffort(const vector<vector<int>>& tasks) { // @5
        int n = int(tasks.size()); // @6
        vector<vector<int>> order = tasks; // @7
        stable_sort(order.begin(), order.end(), [](const auto& a, const auto& b) { return a[1] - a[0] > b[1] - b[0]; }); // @8
        int spent = 0; // @9
        int need = 0; // @10
        for (int i = 0; i < n; ++i) { // @11
            int bound = spent + order[i][1]; // @12
            need = max(need, bound); // @13
            spent += order[i][0]; // @14
        }
        return need; // @16
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,10);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,1,10000);
for(auto& row:a) in.check(row[0]<=row[1],"消耗不能超过门槛。"); return s.minimumEffort(a);
