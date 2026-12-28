class Solution {
public:
    int numIslands(vector<vector<char>>& a) { // @5
        int m = a.size(), n = m ? a[0].size() : 0; // @6
        vector<int> parent(m*n); // @7
        vector<int> size(m*n); // @8
        fill(parent.begin(), parent.end(), -1); // @9
        int count = 0; // @10
        for (int i = 0; i < m; i++) { // @11
            for (int j = 0; j < n; j++) { // @12
                if (a[i][j] == '0') continue; // @13
                int p = i * n + j; // @14
                parent[p] = p; // @15
                size[p] = 1; // @16
                count++; // @17
                for (int side = 0; side < 2; side++) { // @18
                    if (side == 1 && j == 0) continue; // @19
                    int q = side == 0 ? p - n : p - 1; // @20
                    if (q < 0 || parent[q] < 0) continue; // @21
                    int x = find(parent, p), y = find(parent, q); // @22
                    if (x == y) continue; // @23
                    if (size[x] < size[y]) { // @24
                        int tmp = x; // @25
                        x = y; // @26
                        y = tmp; // @27
                    }
                    parent[y] = x; // @29
                    size[x] += size[y]; // @30
                    count--; // @31
                }
            }
        }
        return count; // @35
    }
    int find(vector<int>& parent, int p) { // @37
        while (p != parent[p]) { // @38
            parent[p] = parent[parent[p]]; // @39
            p = parent[p]; // @40
        }
        return p; // @42
    }
};
%%
auto g = in.chars();
in.check(g.size() <= 8 && (g.empty() || g[0].size() <= 8), "最多 8 × 8 格");
for (const auto& row : g) {
    in.check(!row.empty() && row.size() == g[0].size(), "网格各行必须等长");
    for (char x : row) in.check(x == '0' || x == '1', "每行只含 0、1，行间用空格分隔");
}
return s.numIslands(g);
