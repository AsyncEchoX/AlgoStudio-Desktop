class Solution {
public:
    vector<vector<int>> queensAttacktheKing(vector<vector<int>>& queens, vector<int>& king) { // @5
        int n = int(queens.size()); // @6
        vector<int> hit(64); // @7
        vector<vector<int>> board(8, vector<int>(8)); // @8
        for (auto& p : queens) { // @9
            board[p[0]][p[1]] = 1; // @10
        }
        for (int dr = -1; dr < 2; ++dr) { // @12
            for (int dc = -1; dc < 2; ++dc) { // @13
                if (dr != 0 || dc != 0) { // @14
                    int r = king[0] + dr; // @15
                    int c = king[1] + dc; // @16
                    while (r >= 0 && r < 8 && c >= 0 && c < 8) { // @17
                        if (board[r][c] == 1) { // @18
                            hit[r * 8 + c] = 1; // @19
                            break; // @20
                        }
                        r += dr; // @22
                        c += dc; // @23
                    }
                }
            }
        }
        vector<vector<int>> out; // @28
        for (int i = 0; i < 64; ++i) { // @29
            if (hit[i] == 1) { // @30
                out.push_back({i / 8, i % 8}); // @31
            }
        }
        return out; // @34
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
