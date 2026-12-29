class Solution {
public:
    int findCircleNum(vector<vector<int>>& matrix) { // @5
        int n = int(matrix.size()); // @6
        vector<bool> seen = vector<bool>(n); // @7
        int count = 0; // @8
        deque<int> queue = deque<int>(); // @9
        for (int start = 0; start < n; ++start) { // @10
            if (bool(seen[start])) { // @11
                continue; // @12
            }
            count += 1; // @14
            seen[start] = true; // @15
            queue.push_back(start); // @16
            while (int(queue.size()) > 0) { // @17
                int u = queue.front(); // @18
                queue.pop_front(); // @19
                for (int v = 0; v < n; ++v) { // @20
                    if (matrix[u][v] == 1 && !bool(seen[v])) { // @21
                        seen[v] = true; // @22
                        queue.push_back(v); // @23
                    }
                }
            }
        }
        return count; // @28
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
