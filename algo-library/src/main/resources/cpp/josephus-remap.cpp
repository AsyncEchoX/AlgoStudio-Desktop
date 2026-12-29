class Solution {
public:
    int lastRemaining(int n, int m) { // @5
        int survivor = 0; // @6
        for (int size = 2; size < n + 1; ++size) { // @7
            survivor = (survivor + m) % size; // @8
        }
        return survivor; // @10
    }
};
%%
auto n = in.num();
auto m = in.num();
in.check(1 <= n && n <= 96, "n 取值为 1 至 96。"s);
in.check(1 <= m && m <= 10000000, "m 取值为 1 至 10000000。"s);
return s.lastRemaining(n, m);
