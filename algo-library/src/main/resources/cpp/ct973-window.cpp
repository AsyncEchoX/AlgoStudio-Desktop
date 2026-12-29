class Solution {
public:
    int maxSideLength(const vector<vector<int>>& mat, int threshold) { // @5
        int m = int(mat.size()); // @6
        int n = int(mat[0].size()); // @7
        int lo = 0; // @8
        int hi = min(m, n); // @9
        while (lo < hi) { // @10
            int side = (lo + hi + 1) / 2; // @11
            vector<int> col(n); // @12
            bool found = false; // @13
            for (int i = 0; i < m; ++i) { // @14
                int value = 0; // @15
                for (int j = 0; j < n; ++j) { // @16
                    col[j] += mat[i][j]; // @17
                    if (i >= side) { // @18
                        col[j] -= mat[i - side][j]; // @19
                    }
                    value += col[j]; // @21
                    if (j >= side) { // @22
                        value -= col[j - side]; // @23
                    }
                    if (i + 1 >= side && j + 1 >= side && value <= threshold) { // @25
                        found = true; // @26
                    }
                }
            }
            if (found) { // @30
                lo = side; // @31
            } else { // @32
                hi = side - 1; // @33
            }
        }
        return lo; // @36
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,16);
in.range(int(a[0].size()),1,16);
for(const auto& row:a) for(int v:row) in.range(v,0,10000);
int k=in.range(in.num(),0,100000);
return s.maxSideLength(a, k);
