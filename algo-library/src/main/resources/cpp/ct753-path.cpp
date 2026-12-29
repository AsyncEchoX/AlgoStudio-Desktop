class Solution {
public:
    int getMaximumGold(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<int> pos(m * n); // @8
        vector<int> gold(m * n); // @9
        int k = 0; // @10
        for (int r = 0; r < m; ++r) { // @11
            for (int c = 0; c < n; ++c) { // @12
                if (grid[r][c] > 0) { // @13
                    pos[k] = r * n + c; // @14
                    gold[k] = grid[r][c]; // @15
                    k += 1; // @16
                }
            }
        }
        int best = 0; // @20
        vector<int> path(k); // @21
        vector<int> cursor(k); // @22
        vector<int> used(k); // @23
        for (int first = 0; first < k; ++first) { // @24
            int d = 0; // @25
            path[0] = first; // @26
            used[first] = 1; // @27
            cursor[0] = 0; // @28
            int total = gold[first]; // @29
            while (d >= 0) { // @30
                int u = path[d]; // @31
                best = max(best, total); // @32
                if (cursor[d] == k) { // @33
                    used[u] = 0; // @34
                    total -= gold[u]; // @35
                    d -= 1; // @36
                }
                else { // @38
                    int v = cursor[d]; // @39
                    cursor[d] += 1; // @40
                    int gap = abs(pos[u] / n - pos[v] / n) + abs(pos[u] % n - pos[v] % n); // @41
                    if (gap == 1 && used[v] == 0) { // @42
                        d += 1; // @43
                        path[d] = v; // @44
                        used[v] = 1; // @45
                        cursor[d] = 0; // @46
                        total += gold[v]; // @47
                    }
                }
            }
        }
        return best; // @52
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=5,"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,100);

int count=0; for(auto& row:a) for(int x:row) if(x>0) count++; in.check(a[0].size()<=5 && count<=7,"网格过大。");
return s.getMaximumGold(a);
