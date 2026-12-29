class Solution {
public:
    vector<string> triangleJudgement(vector<vector<int>>& rows) { // @5
        int n = int(rows.size()); // @6
        vector<string> out; // @7
        for (int i = 0; i < n; ++i) { // @8
            const auto& row = rows[i]; // @9
            int longest = max(row[0], max(row[1], row[2])); // @10
            long long total = 1LL * row[0] + row[1] + row[2]; // @11
            bool ok = total - longest > longest; // @12
            out.push_back(ok ? "Yes" : "No"); // @13
        }
        return out; // @15
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=16 && (int(a.size())==0 || int(a[0].size())==3),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,1,2147483647);

return s.triangleJudgement(a);
