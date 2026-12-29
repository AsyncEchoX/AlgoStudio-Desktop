class Solution {
public:
    int trailingZeroes(int n) { // @5
        int rest = n; // @6
        int digits = 0; // @7
        while (rest > 0) { // @8
            digits += rest % 5; // @9
            rest = rest / 5; // @10
        }
        return (n - digits) / 4; // @12
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 1000000000, "n 取值为 0 至 1000000000。"s);
return s.trailingZeroes(n);
