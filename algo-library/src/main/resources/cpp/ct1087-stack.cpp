class Solution {
public:
    int numSubmat(const vector<vector<int>>& mat) { // @5
        int m = int(mat.size()); // @6
        int n = int(mat[0].size()); // @7
        int total = 0; // @8
        vector<int> height(n); // @9
        vector<int> level(n); // @10
        vector<int> count(n); // @11
        for (int i = 0; i < m; ++i) { // @12
            int top = 0; // @13
            int sum = 0; // @14
            for (int j = 0; j < n; ++j) { // @15
                height[j] = (height[j] + 1) * mat[i][j]; // @16
                int width = 1; // @17
                while (top > 0 && level[top - 1] >= height[j]) { // @18
                    --top; // @19
                    sum -= level[top] * count[top]; // @20
                    width += count[top]; // @21
                }
                level[top] = height[j]; // @23
                count[top] = width; // @24
                ++top; // @25
                sum += height[j] * width; // @26
                total += sum; // @27
            }
        }
        return total; // @30
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,20);
in.range(int(a[0].size()),1,20);
for(const auto& row:a) for(int v:row) in.range(v,0,1);
return s.numSubmat(a);
