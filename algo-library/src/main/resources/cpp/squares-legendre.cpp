class Solution {
public:
    int numSquares(int n) { // @5
        if (n == 0) { // @6
            return 0; // @7
        }
        int root = static_cast<int>(sqrt(n)); // @9
        if (root * root == n) { // @10
            return 1; // @11
        }
        int reduced = n; // @13
        while (reduced % 4 == 0) { // @14
            reduced /= 4; // @15
        }
        if (reduced % 8 == 7) { // @17
            return 4; // @18
        }
        for (int first = 1; first < root + 1; ++first) { // @20
            int remain = n - first * first; // @21
            int second = static_cast<int>(sqrt(remain)); // @22
            if (second * second == remain) { // @23
                return 2; // @24
            }
        }
        return 3; // @27
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 80, "n 取值为 0 至 80。"s);
return s.numSquares(n);
