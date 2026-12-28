class Solution {
public:
    int maxAreaOfIsland(vector<vector<int>>& a) { // @5
        int best = 0; // @6
        for (int r = 0; r < int(a.size()); r++) { // @7
            for (int c = 0; c < int(a[r].size()); c++) { // @8
                if (a[r][c] == 1) { // @9
                    int area = flood(a, r, c); // @10
                    best = max(best, area); // @11
                }
            }
        }
        return best; // @15
    }
    int flood(vector<vector<int>>& a, int r, int c) { // @17
        if (r < 0 || r >= int(a.size()) || c < 0 || c >= int(a[r].size()) || a[r][c] == 0) { // @18
            return 0; // @19
        }
        a[r][c] = 0; // @21
        int area = 1; // @22
        area += flood(a, r - 1, c); // @23
        area += flood(a, r + 1, c); // @24
        area += flood(a, r, c - 1); // @25
        area += flood(a, r, c + 1); // @26
        return area; // @27
    }
};
%%
auto a=in.grid();
in.check(a.size()<=16,"最多 16 行");
for(auto& row:a){in.check(row.size()<=16,"最多 16 列"); for(int x:row)in.check(x==0||x==1,"地图只允许填写 0 或 1");}
return s.maxAreaOfIsland(a);
