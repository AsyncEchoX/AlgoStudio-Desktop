class Solution {
public:
    int findKthNumber(int n, int k) { // @5
        int prefix = 1; // @6
        k -= 1; // @7
        while (k > 0) { // @8
            long long left = static_cast<long long>(prefix); // @9
            long long right = left + 1; // @10
            int size = 0; // @11
            while (left <= n) { // @12
                size += static_cast<int>(std::min(right, 1LL * (n + 1)) - left); // @13
                left *= 10; // @14
                right *= 10; // @15
            }
            if (k >= size) { // @17
                prefix += 1; // @18
                k -= size; // @19
            } else { // @20
                prefix *= 10; // @21
                k -= 1; // @22
            }
        }
        return prefix; // @25
    }
};
%%
auto n = in.num();
auto k = in.num();
in.check(1 <= n && n <= 1000000000, "n 取值为 1 至 1000000000。"s);
in.check(1 <= k && k <= n, "排名必须在 1 至 n 之间。"s);
return s.findKthNumber(n, k);
