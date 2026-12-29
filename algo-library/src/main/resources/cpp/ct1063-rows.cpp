class Solution {
public:
    vector<int> rangeSums(vector<vector<int>>& a, vector<vector<int>>& ops) { // @5
        int m = int(a.size()); // @6
        int n = int(a[0].size()); // @7
        vector<int> out; // @8
        vector<vector<int>> prefix(m, vector<int>(n + 1)); // @9
        for (int r = 0; r < m; ++r) { // @10
            for (int c = 0; c < n; ++c) { // @11
                prefix[r][c + 1] = prefix[r][c] + a[r][c]; // @12
            }
        }
        for (auto& p : ops) { // @15
            int r = p[1]; // @16
            int c = p[2]; // @17
            if (p[0] == 0) { // @18
                int delta = p[3] - a[r][c]; // @19
                a[r][c] = p[3]; // @20
                for (int j = c + 1; j < n + 1; ++j) { // @21
                    prefix[r][j] += delta; // @22
                }
            }
            else { // @25
                int total = 0; // @26
                for (int i = r; i < p[3] + 1; ++i) { // @27
                    total += prefix[i][p[4] + 1] - prefix[i][c]; // @28
                }
                out.push_back(total); // @30
            }
        }
        return out; // @33
    }
};
%%
auto a=in.grid(),ops=in.grid();
in.check(int(a.size()) >= 1 && int(a.size()) <= 6 && int(a[0].size()) <= 6 && int(ops.size()) <= 16 && (int(ops.size()) == 0 || int(ops[0].size()) == 5),"尺寸或操作数量无效。");
for(auto& row:a)for(int v:row)in.range(v,-1000000,1000000);

for(auto& p:ops){
in.check(p[1] >= 0 && p[1] < int(a.size()) && p[2] >= 0 && p[2] < int(a[0].size()) && ((p[0] == 0 && p[3] >= -1000000 && p[3] <= 1000000 && p[4] == 0) || (p[0] == 1 && p[3] >= p[1] && p[3] < int(a.size()) && p[4] >= p[2] && p[4] < int(a[0].size()))),"修改或查询操作无效。");
}
return s.rangeSums(a,ops);
