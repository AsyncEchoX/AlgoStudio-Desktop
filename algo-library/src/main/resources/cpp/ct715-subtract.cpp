class Solution {
public:
    vector<string> triangleJudgement(vector<vector<int>>& rows) { // @5
        int n = int(rows.size()); // @6
        vector<string> out; // @7
        for (int i = 0; i < n; ++i) { // @8
            const auto& row = rows[i]; // @9
            int x = row[0]; // @10
            int y = row[1]; // @11
            int z = row[2]; // @12
            bool okX = y > x - z; // @13
            bool okY = z > y - x; // @14
            bool okZ = x > z - y; // @15
            bool ok = okX && okY && okZ; // @16
            out.push_back(ok ? "Yes" : "No"); // @17
        }
        return out; // @19
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=16 && (int(a.size())==0 || int(a[0].size())==3),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,1,2147483647);

return s.triangleJudgement(a);
