class Solution {
public:
    void rotate(vector<vector<int>>& a) { // @5
        int n = int(a.size()); // @6
        for (int lo = 0; lo < n / 2; lo++) { // @7
            int hi = n - 1 - lo; // @8
            for (int j = lo; j < hi; j++) { // @9
                int k = n - 1 - j; // @10
                int top = a[lo][j]; // @11
                a[lo][j] = a[k][lo]; // @12
                a[k][lo] = a[hi][k]; // @13
                a[hi][k] = a[j][hi]; // @14
                a[j][hi] = top; // @15
            }
        }
        return; // @18
    }
};
%%
auto a = in.grid();
in.check(a.size() <= 16 && (a.empty() || a.size() == a[0].size()), "顺时针原地旋转需要不超过 16 阶的方阵");
s.rotate(a);
return a;
