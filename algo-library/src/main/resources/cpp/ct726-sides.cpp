class Solution {
public:
    double largestTriangleArea(const vector<vector<int>>& points) { // @5
        int n = int(points.size()); // @6
        vector<vector<long long>> dist(n, vector<long long>(n)); // @7
        for (int i = 0; i < n; ++i) { // @8
            for (int j = i + 1; j < n; ++j) { // @9
                int dx = points[i][0] - points[j][0]; // @10
                int dy = points[i][1] - points[j][1]; // @11
                dist[i][j] = dx * dx + dy * dy; // @12
            }
        }
        long long best = 0; // @15
        for (int i = 0; i < n - 2; ++i) { // @16
            for (int j = i + 1; j < n - 1; ++j) { // @17
                for (int k = j + 1; k < n; ++k) { // @18
                    long long a = dist[i][j]; // @19
                    long long b = dist[i][k]; // @20
                    long long c = dist[j][k]; // @21
                    long long term = a + b - c; // @22
                    best = max(best, 4 * a * b - term * term); // @23
                }
            }
        }
        return sqrt(best) / 4.0; // @27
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
