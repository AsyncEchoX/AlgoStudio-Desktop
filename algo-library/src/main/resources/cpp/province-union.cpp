class Solution {
public:
    int findCircleNum(vector<vector<int>>& matrix) { // @5
        int n = int(matrix.size()); // @6
        vector<int> parent = vector<int>(n); // @7
        vector<int> size = vector<int>(n); // @8
        int count = n; // @9
        for (int i = 0; i < n; ++i) { // @10
            parent[i] = i; // @11
            size[i] = 1; // @12
        }
        for (int i = 0; i < n; ++i) { // @14
            for (int j = i + 1; j < n; ++j) { // @15
                if (matrix[i][j] == 0) { // @16
                    continue; // @17
                }
                int a = rootOf(parent, i); // @19
                int b = rootOf(parent, j); // @20
                if (a == b) { // @21
                    continue; // @22
                }
                if (size[a] < size[b]) { // @24
                    int tmp = a; // @25
                    a = b; // @26
                    b = tmp; // @27
                }
                parent[b] = a; // @29
                size[a] += size[b]; // @30
                count -= 1; // @31
            }
        }
        return count; // @34
    }

    int rootOf(vector<int>& parent, int u) { // @37
        while (u != parent[u]) { // @38
            parent[u] = parent[parent[u]]; // @39
            u = parent[u]; // @40
        }
        return u; // @42
    }
};
%%
auto matrix = in.grid();
in.check(1 <= int(matrix.size()) && int(matrix.size()) <= 12, "矩阵行数超出范围。"s);
for (const auto& rowCheck : matrix) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 12, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(0 <= cell && cell <= 1, "请检查矩阵中的值。"s);
    }
}
in.check(int(matrix.size()) == int(matrix[0].size()), "必须是方阵。"s);
for (int rIn = 0; rIn < int(matrix.size()); ++rIn) {
    in.check(matrix[rIn][rIn] == 1, "对角线必须为一。"s);
    for (int cIn = 0; cIn < rIn; ++cIn) {
        in.check(matrix[rIn][cIn] == matrix[cIn][rIn], "无向连接必须对称。"s);
    }
}
return s.findCircleNum(matrix);
