class Solution {
public:
    int movingCount(int m, int n, int k) { // @5
        vector<vector<int>> board(m, vector<int>(n)); // @6
        for (int r = 0; r < m; ++r) { // @7
            for (int c = 0; c < n; ++c) { // @8
                int sum = r / 10 + r % 10 + c / 10 + c % 10; // @9
                board[r][c] = sum > k ? -1 : 0; // @10
            }
        }
        vector<int> parent(m * n); // @13
        fill(parent.begin(), parent.end(), -1); // @14
        for (int r = 0; r < m; ++r) { // @15
            for (int c = 0; c < n; ++c) { // @16
                if (board[r][c] == 0) { // @17
                    for (int p = 0; p < 2; ++p) { // @18
                        int u = r - (p == 0 ? 1 : 0); // @19
                        int v = c - (p == 1 ? 1 : 0); // @20
                        if (u >= 0 && v >= 0 && board[u][v] == 0) { // @21
                            int a = r * n + c; // @22
                            int b = u * n + v; // @23
                            while (parent[a] >= 0) { // @24
                                a = parent[a]; // @25
                            }
                            while (parent[b] >= 0) { // @27
                                b = parent[b]; // @28
                            }
                            if (a != b) { // @30
                                if (parent[a] > parent[b]) { // @31
                                    int tmp = a; // @32
                                    a = b; // @33
                                    b = tmp; // @34
                                }
                                parent[a] += parent[b]; // @36
                                parent[b] = a; // @37
                            }
                        }
                    }
                }
            }
        }
        int root = 0; // @44
        while (parent[root] >= 0) { // @45
            root = parent[root]; // @46
        }
        return -parent[root]; // @48
    }
};
%%
auto a = in.ints();
in.check(a.size() == 3, "请输入行数、列数和数位和上限。");
return s.movingCount(in.range(a[0], 1, 12), in.range(a[1], 1, 12), in.range(a[2], 0, 20));
