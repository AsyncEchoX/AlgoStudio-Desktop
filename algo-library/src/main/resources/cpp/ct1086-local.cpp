class Solution {
public:
    string closestDistance(vector<vector<int>>& points) { // @5
        int n = int(points.size()); // @6
        vector<int> order(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            order[i] = i; // @9
        }
        stable_sort(order.begin(), order.end(), [&](int i, int j) { return points[i][0] < points[j][0]; }); // @11
        int best = 800000001; // @12
        for (int p = 0; p < n; ++p) { // @13
            int i = order[p]; // @14
            for (int q = p + 1; q < n; ++q) { // @15
                int j = order[q]; // @16
                int dx = points[j][0] - points[i][0]; // @17
                if (dx * dx >= best) { // @18
                    break; // @19
                }
                int dy = points[j][1] - points[i][1]; // @21
                best = min(best, dx * dx + dy * dy); // @22
            }
        }
        int scaled = int(sqrt(best) * 100 + 0.5); // @25
        string frac = to_string(100 + scaled % 100).substr(1); // @26
        return to_string(scaled / 100) + "." + frac; // @27
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=2 && int(a.size())<=32 && (int(a.size())==0 || int(a[0].size())==2),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,-10000,10000);

in.check(set<vector<int>>(a.begin(),a.end()).size()==a.size(),"点不能重复。");
return s.closestDistance(a);
