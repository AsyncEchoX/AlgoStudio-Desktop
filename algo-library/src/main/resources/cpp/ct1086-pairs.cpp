class Solution {
public:
    string closestDistance(vector<vector<int>>& points) { // @5
        int n = int(points.size()); // @6
        int best = 800000001; // @7
        for (int p = 0; p < n; ++p) { // @8
            int i = p; // @9
            for (int q = p + 1; q < n; ++q) { // @10
                int j = q; // @11
                int dx = points[j][0] - points[i][0]; // @12
                int dy = points[j][1] - points[i][1]; // @13
                best = min(best, dx * dx + dy * dy); // @14
            }
        }
        int scaled = int(sqrt(best) * 100 + 0.5); // @17
        string frac = to_string(100 + scaled % 100).substr(1); // @18
        return to_string(scaled / 100) + "." + frac; // @19
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=2 && int(a.size())<=32 && (int(a.size())==0 || int(a[0].size())==2),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,-10000,10000);

in.check(set<vector<int>>(a.begin(),a.end()).size()==a.size(),"点不能重复。");
return s.closestDistance(a);
