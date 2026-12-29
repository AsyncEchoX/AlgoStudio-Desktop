class Solution {
public:
    vector<vector<int>> queensAttacktheKing(vector<vector<int>>& queens, vector<int>& king) { // @5
        int n = int(queens.size()); // @6
        vector<int> hit(64); // @7
        vector<int> best(9); // @8
        vector<int> at(9); // @9
        for (auto& p : queens) { // @10
            int x = p[0] - king[0]; // @11
            int y = p[1] - king[1]; // @12
            if (x == 0 || y == 0 || abs(x) == abs(y)) { // @13
                int dr = (x > 0) - (x < 0); // @14
                int dc = (y > 0) - (y < 0); // @15
                int key = 3 * (dr + 1) + dc + 1; // @16
                int d = max(abs(x), abs(y)); // @17
                if (best[key] == 0 || d < best[key]) { // @18
                    best[key] = d; // @19
                    at[key] = p[0] * 8 + p[1]; // @20
                }
            }
        }
        for (int i = 0; i < 9; ++i) { // @24
            if (best[i] > 0) { // @25
                hit[at[i]] = 1; // @26
            }
        }
        vector<vector<int>> out; // @29
        for (int i = 0; i < 64; ++i) { // @30
            if (hit[i] == 1) { // @31
                out.push_back({i / 8, i % 8}); // @32
            }
        }
        return out; // @35
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=63 && (int(a.size())==0 || int(a[0].size())==2),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,7);

auto k=in.ints();
in.check(int(k.size())>=2 && int(k.size())<=2,"数据尺寸无效。");
for(int x:k) in.range(x,0,7);
set<int> seen={k[0]*8+k[1]};for(auto& p:a)in.check(seen.insert(p[0]*8+p[1]).second,"棋子重叠。");
return s.queensAttacktheKing(a,k);
