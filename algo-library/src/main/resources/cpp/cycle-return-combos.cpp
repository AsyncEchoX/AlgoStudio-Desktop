class Solution {
public:
    long long returnWays(int n) { // @5
        long long choose = 1LL; // @6
        long long total = 0LL; // @7
        for (int r = 0; r < n + 1; ++r) { // @8
            if ((2 * r - n) % 10 == 0) { // @9
                total += choose; // @10
            }
            if (r < n) { // @12
                choose = choose * (n - r) / (r + 1); // @13
            }
        }
        return total; // @16
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 50, "n 取值为 0 至 50。"s);
return s.returnWays(n);
