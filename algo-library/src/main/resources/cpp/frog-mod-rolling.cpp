class Solution {
public:
    int numWays(int n) { // @5
        int a = 1; // @6
        int b = 1; // @7
        if (n == 0) { // @8
            return a; // @9
        }
        for (int i = 0; i < n; ++i) { // @11
            int following = (a + b) % 1000000007; // @12
            a = b; // @13
            b = following; // @14
        }
        return a; // @16
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 100, "n 取值为 0 至 100。"s);
return s.numWays(n);
