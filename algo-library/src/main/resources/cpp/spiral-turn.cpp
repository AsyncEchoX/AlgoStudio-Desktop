class Solution {
public:
    vector<int> spiralOrder(const vector<vector<int>>& a) { // @5
        int m = a.size(), n = m ? a[0].size() : 0; // @6
        vector<int> ans; // @7
        vector<vector<bool>> seen(m,vector<bool>(n)); // @8
        int dr[] = {0, 1, 0, -1}; // @9
        int dc[] = {1, 0, -1, 0}; // @10
        int r = 0, c = 0, d = 0; // @11
        for (int i = 0; i < m * n; i++) { // @12
            ans.push_back(a[r][c]); // @13
            seen[r][c] = true; // @14
            if (i + 1 == m * n) break; // @15
            int x = r + dr[d], y = c + dc[d]; // @16
            if (x < 0 || x >= m || y < 0 || y >= n || seen[x][y]) { // @17
                d = (d + 1) % 4; // @18
            }
            r += dr[d]; // @20
            c += dc[d]; // @21
        }
        return ans; // @23
    }
};
%%
auto matrix = in.grid();
in.check(matrix.size() <= 16 && (matrix.empty() || matrix[0].size() <= 16), "矩阵最多 16 行、16 列");
return s.spiralOrder(matrix);
