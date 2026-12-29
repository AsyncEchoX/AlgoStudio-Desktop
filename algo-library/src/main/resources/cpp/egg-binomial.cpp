class Solution {
public:
    int superEggDrop(int k, int n) { // @5
        int left = 0; // @6
        int right = n; // @7
        while (left < right) { // @8
            int moves = left + (right - left) / 2; // @9
            long long term = 1LL; // @10
            long long covers = 0LL; // @11
            for (int j = 1; j < std::min(k, moves) + 1; ++j) { // @12
                term = term * (moves - j + 1) / j; // @13
                covers += term; // @14
                if (covers >= n) { // @15
                    break; // @16
                }
            }
            if (covers >= n) { // @19
                right = moves; // @20
            } else { // @21
                left = moves + 1; // @22
            }
        }
        return left; // @25
    }
};
%%
auto k = in.num();
auto n = in.num();
in.check(1 <= k && k <= 20, "k 取值为 1 至 20。"s);
in.check(0 <= n && n <= 100000, "n 取值为 0 至 100000。"s);
return s.superEggDrop(k, n);
