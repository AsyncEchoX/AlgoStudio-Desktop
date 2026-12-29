class Solution {
public:
    int numWays(int n, int k) { // @5
        int total = 0; // @6
        int limit = n / 2; // @7
        for (int d = 0; d <= limit; ++d) { // @8
            int blocks = n - d; // @9
            int choose = 1; // @10
            for (int j = 1; j <= d; ++j) { // @11
                choose = choose * (blocks - j + 1) / j; // @12
            }
            int colors = k; // @14
            for (int j = 1; j < blocks; ++j) { // @15
                colors *= k - 1; // @16
            }
            total += choose * colors; // @18
        }
        return total; // @20
    }
};
%%
int a=in.range(in.num(),1,10);
int b=in.range(in.num(),1,8);
return s.numWays(a, b);
