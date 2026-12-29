class Solution {
public:
    int minFallingPathSum(const vector<vector<int>>& matrix) { // @5
        int n = int(matrix.size()); // @6
        int cells = n * n; // @7
        vector<int> fixed(cells); // @8
        priority_queue<int, vector<int>, greater<int>> queue; // @9
        for (int j = 0; j < n; ++j) { // @10
            int code = (matrix[0][j] + 100) * cells + j; // @11
            queue.push(code); // @12
        }
        while (!queue.empty()) { // @14
            int code = queue.top(); queue.pop(); // @15
            int id = code % cells; // @16
            if (fixed[id] == 0) { // @17
                fixed[id] = 1; // @18
                int cost = code / cells; // @19
                int i = id / n; // @20
                int j = id % n; // @21
                if (i == n - 1) { // @22
                    return cost - 100 * n; // @23
                }
                int lo = max(0, j - 1); // @25
                int hi = min(n - 1, j + 1); // @26
                for (int k = lo; k <= hi; ++k) { // @27
                    int sum = cost + matrix[i + 1][k] + 100; // @28
                    int next = sum * cells + (i + 1) * n + k; // @29
                    queue.push(next); // @30
                }
            }
        }
        return 0; // @34
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,16);
in.range(int(a[0].size()),1,16);
for(const auto& row:a) for(int v:row) in.range(v,-100,100);
in.check(a.size()==a[0].size(),"需要方阵。");
return s.minFallingPathSum(a);
