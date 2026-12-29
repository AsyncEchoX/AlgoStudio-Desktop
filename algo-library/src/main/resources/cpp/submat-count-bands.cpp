class Solution {
public:
    int numSubmatrixSumTarget(vector<vector<int>>& matrix, int target) { // @5
        int m = int(matrix.size()); // @6
        int n = int(matrix[0].size()); // @7
        int width = std::max(m, n); // @8
        int height = std::min(m, n); // @9
        int answer = 0; // @10
        for (int top = 0; top < height; ++top) { // @11
            vector<int> sums = vector<int>(width); // @12
            for (int bottom = top; bottom < height; ++bottom) { // @13
                unordered_map<int, int> freq = unordered_map<int, int>(); // @14
                freq[0] = 1; // @15
                int prefix = 0; // @16
                for (int i = 0; i < width; ++i) { // @17
                    int value = m <= n ? matrix[bottom][i] : matrix[i][bottom]; // @18
                    sums[i] += value; // @19
                    prefix += sums[i]; // @20
                    answer += (freq.contains(prefix - target) ? freq.at(prefix - target) : 0); // @21
                    freq[prefix] = (freq.contains(prefix) ? freq.at(prefix) : 0) + 1; // @22
                }
            }
        }
        return answer; // @26
    }
};
%%
auto matrix = in.grid();
auto target = in.num();
in.check(1 <= int(matrix.size()) && int(matrix.size()) <= 7, "矩阵行数超出范围。"s);
for (const auto& rowCheck : matrix) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 7, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(-1000 <= cell && cell <= 1000, "请检查矩阵中的值。"s);
    }
}
in.check(-100000 <= target && target <= 100000, "target 取值为 -100000 至 100000。"s);
return s.numSubmatrixSumTarget(matrix, target);
