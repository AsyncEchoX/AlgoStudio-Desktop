class Solution {
public:
    vector<vector<int>> getSkyline(vector<vector<int>>& buildings) { // @5
        int n = int(buildings.size()); // @6
        int m = 2 * n; // @7
        vector<int> xs(m); // @8
        for (int i = 0; i < n; ++i) { // @9
            xs[2 * i] = buildings[i][0]; // @10
            xs[2 * i + 1] = buildings[i][1]; // @11
        }
        sort(xs.begin(), xs.end()); // @13
        vector<int> order(n); // @14
        for (int i = 0; i < n; ++i) { // @15
            order[i] = i; // @16
        }
        stable_sort(order.begin(), order.end(), [&](int i, int j) { return buildings[i][0] < buildings[j][0]; }); // @18
        priority_queue<pair<int,int>> heap; // @19
        int p = 0; // @20
        vector<vector<int>> out; // @21
        int prev = 0; // @22
        for (int i = 0; i < m; ++i) { // @23
            int x = xs[i]; // @24
            while (p < n && buildings[order[p]][0] <= x) { // @25
                int id = order[p]; // @26
                heap.push({buildings[id][2],-id}); // @27
                p += 1; // @28
            }
            while (!heap.empty() && buildings[-heap.top().second][1] <= x) { // @30
                heap.pop(); // @31
            }
            int h = heap.empty() ? 0 : heap.top().first; // @33
            if (h != prev) { // @34
                out.push_back({x,h}); // @35
                prev = h; // @36
            }
        }
        return out; // @39
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=18 && (int(a.size())==0 || int(a[0].size())==3),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,2147483647);

for(auto& p:a)in.check(p[0]<p[1]&&p[2]>0,"建筑宽高必须为正。");
return s.getSkyline(a);
