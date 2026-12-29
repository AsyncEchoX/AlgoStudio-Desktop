class Solution {
public:
    double largestTriangleArea(const vector<vector<int>>& points) { // @5
        int n = int(points.size()); // @6
        int best = 0; // @7
        for (int i = 0; i < n - 2; ++i) { // @8
            for (int j = i + 1; j < n - 1; ++j) { // @9
                for (int k = j + 1; k < n; ++k) { // @10
                    int ax = points[j][0] - points[i][0]; // @11
                    int ay = points[j][1] - points[i][1]; // @12
                    int bx = points[k][0] - points[i][0]; // @13
                    int by = points[k][1] - points[i][1]; // @14
                    int cross = ax * by - ay * bx; // @15
                    best = max(best, abs(cross)); // @16
                }
            }
        }
        return best / 2.0; // @20
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),3,16);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,-50,50);
set<vector<int>> keys(a.begin(),a.end());
in.check(keys.size()==a.size(),"坐标不能重复。");
return s.largestTriangleArea(a);
