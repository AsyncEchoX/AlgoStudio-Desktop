class Solution {
public:
    int minSubArrayLen(int target, vector<int>& a) { // @5
        int n = int(a.size()), best = n + 1; // @6
        vector<long long> sum(n + 1); // @7
        for (int i = 0; i < n; i++) { // @8
            sum[i + 1] = sum[i] + a[i]; // @9
        }
        for (int l = 0; l < n; l++) { // @11
            long long need = sum[l] + target; // @12
            int lo = l + 1, hi = n + 1; // @13
            while (lo < hi) { // @14
                int mid = lo + (hi - lo) / 2; // @15
                if (sum[mid] >= need) { // @16
                    hi = mid; // @17
                } else { // @18
                    lo = mid + 1; // @19
                }
            }
            if (lo <= n) { // @22
                best = min(best, lo - l); // @23
            }
        }
        return best > n ? 0 : best; // @26
    }
};
%%
auto a = in.ints();
for (int x : a) in.check(x > 0, "此窗口算法需要所有元素都是正数");
int target = in.range(in.num(), 1, INT_MAX);
return s.minSubArrayLen(target, a);
