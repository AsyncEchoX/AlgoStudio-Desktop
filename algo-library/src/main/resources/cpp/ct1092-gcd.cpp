class Solution {
public:
    bool checkStraightLine(const vector<vector<int>>& coordinates) { // @5
        int n = int(coordinates.size()); // @6
        int x = coordinates[0][0]; // @7
        int y = coordinates[0][1]; // @8
        int dx = 0; // @9
        int dy = 0; // @10
        for (int i = 1; i < n; ++i) { // @11
            int a = coordinates[i][0] - x; // @12
            int b = coordinates[i][1] - y; // @13
            int u = abs(a); // @14
            int v = abs(b); // @15
            while (v != 0) { // @16
                int r = u % v; // @17
                u = v; // @18
                v = r; // @19
            }
            if (a < 0 || (a == 0 && b < 0)) { // @21
                u = -u; // @22
            }
            a /= u; // @24
            b /= u; // @25
            if (i == 1) { // @26
                dx = a; // @27
                dy = b; // @28
            }
            if (dx != a || dy != b) { // @30
                return false; // @31
            }
        }
        return true; // @34
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,40);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,-10000,10000);
in.check(a.size()>=2 && set<vector<int>>(a.begin(),a.end()).size()==a.size(),"至少需要两个互不重复的点。");
return s.checkStraightLine(a);
