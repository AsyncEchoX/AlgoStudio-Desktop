class Solution {
public:
    vector<vector<int>> kClosest(vector<vector<int>>& points, int k) { // @5
        int n = int(points.size()); // @6
        vector<array<int,3>> keys; // @7
        for (const auto& p : points) { // @8
            int d = p[0] * p[0] + p[1] * p[1]; // @9
            keys.push_back({d,p[0],p[1]}); // @10
        }
        sort(keys.begin(),keys.end()); // @12
        vector<vector<int>> out(k, vector<int>(2)); // @13
        for (int i = 0; i < k; ++i) { // @14
            auto key = keys[i]; // @15
            out[i][0] = key[1]; // @16
            out[i][1] = key[2]; // @17
        }
        return out; // @19
    }
};
%%
auto a=in.grid();
in.check(!a.empty() && a.size()<=20 && a[0].size()==2,"坐标格式无效。");
for(auto p:a) for(int x:p) in.range(x,-100,100);
return s.kClosest(a,in.range(in.num(),1,a.size()));
