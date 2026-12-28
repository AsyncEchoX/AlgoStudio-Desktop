class Solution {
public:
    int maxAreaOfIsland(vector<vector<int>>& a) { // @5
        int m = a.size(), n = m ? a[0].size() : 0; // @6
        int d[] = {-1, 0, 1, 0, -1}; // @7
        int ans = 0; // @8
        for (int i = 0; i < m; i++) { // @9
            for (int j = 0; j < n; j++) { // @10
                if (a[i][j] != 1) continue; // @11
                deque<int> q; // @12
                a[i][j] = 0; // @13
                q.push_back(i * n + j); // @14
                int size = 0; // @15
                while (!q.empty()) { // @16
                    int p = q.front(); q.pop_front(); // @17
                    int r = p / n, c = p % n; // @18
                    size++; // @19
                    for (int k = 0; k < 4; k++) { // @20
                        int x = r + d[k], y = c + d[k+1]; // @21
                        if (x >= 0 && x < m && y >= 0 && y < n && a[x][y] == 1) { // @22
                            a[x][y] = 0; // @23
                            q.push_back(x * n + y); // @24
                        }
                    }
                }
                ans = max(ans, size); // @28
            }
        }
        return ans; // @31
    }
};
%%
auto a=in.grid();
in.check(a.size()<=16,"最多 16 行");
for(auto& row:a){in.check(row.size()<=16,"最多 16 列"); for(int x:row)in.check(x==0||x==1,"地图只允许填写 0 或 1");}
return s.maxAreaOfIsland(a);
