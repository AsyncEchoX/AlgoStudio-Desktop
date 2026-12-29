class Solution {
public:
    bool checkStraightLine(const vector<vector<int>>& coordinates) { // @5
        int n = int(coordinates.size()); // @6
        int x = coordinates[0][0]; // @7
        int y = coordinates[0][1]; // @8
        long long dx = coordinates[1][0] - x; // @9
        long long dy = coordinates[1][1] - y; // @10
        for (int i = 2; i < n; ++i) { // @11
            long long a = coordinates[i][0] - x; // @12
            long long b = coordinates[i][1] - y; // @13
            if (dx * b != dy * a) { // @14
                return false; // @15
            }
        }
        return true; // @18
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,40);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,-10000,10000);
in.check(a.size()>=2 && set<vector<int>>(a.begin(),a.end()).size()==a.size(),"至少需要两个互不重复的点。");
return s.checkStraightLine(a);
