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
        vector<int> height(m); // @14
        for (auto& b : buildings) { // @15
            for (int i = 0; i < m; ++i) { // @16
                if (b[0] <= xs[i] && xs[i] < b[1]) { // @17
                    height[i] = max(height[i], b[2]); // @18
                }
            }
        }
        vector<vector<int>> out; // @22
        int prev = 0; // @23
        for (int i = 0; i < m; ++i) { // @24
            int x = xs[i]; // @25
            int h = height[i]; // @26
            if (h != prev) { // @27
                out.push_back({x,h}); // @28
                prev = h; // @29
            }
        }
        return out; // @32
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=18 && (int(a.size())==0 || int(a[0].size())==3),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,2147483647);

for(auto& p:a)in.check(p[0]<p[1]&&p[2]>0,"建筑宽高必须为正。");
return s.getSkyline(a);
