class Solution {
public:
    int numTrees(int n) { // @5
        long long count = 1LL; // @6
        for (int i = 0; i < n; ++i) { // @7
            count = count * (4 * i + 2) / (i + 2); // @8
        }
        return static_cast<int>(count); // @10
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 19, "n 取值为 0 至 19。"s);
return s.numTrees(n);
