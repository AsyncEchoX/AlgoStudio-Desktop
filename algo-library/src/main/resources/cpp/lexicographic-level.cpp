class Solution {
public:
    int findKthNumber(int n, int k) { // @5
        long long scale = 1LL; // @6
        while (scale * 10 <= n) { // @7
            scale *= 10; // @8
        }
        int prefix = 0; // @10
        while (scale > 0) { // @11
            int first = prefix == 0 ? 1 : 0; // @12
            for (int digitValue = first; digitValue < 10; ++digitValue) { // @13
                int candidate = prefix * 10 + digitValue; // @14
                long long tail = std::max(1LL * 0, std::min(scale, n - candidate * scale + 1)); // @15
                long long size = (scale - 1) / 9 + tail; // @16
                if (k > size) { // @17
                    k -= static_cast<int>(size); // @18
                } else { // @19
                    prefix = candidate; // @20
                    k -= 1; // @21
                    break; // @22
                }
            }
            if (k == 0) { // @25
                return prefix; // @26
            }
            scale /= 10; // @28
        }
        return prefix; // @30
    }
};
%%
auto n = in.num();
auto k = in.num();
in.check(1 <= n && n <= 1000000000, "n 取值为 1 至 1000000000。"s);
in.check(1 <= k && k <= n, "排名必须在 1 至 n 之间。"s);
return s.findKthNumber(n, k);
