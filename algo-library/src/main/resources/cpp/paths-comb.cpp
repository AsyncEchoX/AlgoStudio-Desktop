class Solution {
public:
    int uniquePaths(int m, int n) { // @5
        int steps = m + n - 2; // @6
        int k = min(m - 1, n - 1); // @7
        long long value = 1; // @8
        for (int i = 1; i <= k; i++) { // @9
            int factor = steps - k + i; // @10
            value = value * factor / i; // @11
        }
        return (int) value; // @13
    }
};
%%
int m = in.range(in.num(), 1, 17);
int n = in.range(in.num(), 1, 17);
return s.uniquePaths(m, n);
