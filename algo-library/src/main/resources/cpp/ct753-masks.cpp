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
        int size = k * (1 << k); // @21
        vector<int> value(size); // @22
        deque<int> q; // @23
        for (int i = 0; i < k; ++i) { // @24
            int seed = (1 << i) * k + i; // @25
            value[seed] = gold[i]; // @26
            q.push_back(seed); // @27
        }
        while (!q.empty()) { // @29
            int id = q.front(); q.pop_front(); // @30
            int u = id % k; // @31
            int mask = id / k; // @32
            best = max(best, value[id]); // @33
            for (int v = 0; v < k; ++v) { // @34
                int gap = abs(pos[u] / n - pos[v] / n) + abs(pos[u] % n - pos[v] % n); // @35
                if (gap == 1 && (mask & (1 << v)) == 0) { // @36
                    int child = (mask | (1 << v)) * k + v; // @37
                    if (value[child] == 0) { // @38
                        value[child] = value[id] + gold[v]; // @39
                        q.push_back(child); // @40
                    }
                }
            }
        }
        return best; // @45
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=5,"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,100);

int count=0; for(auto& row:a) for(int x:row) if(x>0) count++; in.check(a[0].size()<=5 && count<=7,"网格过大。");
return s.getMaximumGold(a);
