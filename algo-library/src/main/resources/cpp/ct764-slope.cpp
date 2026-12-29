class Solution {
public:
    long long minMoves2(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        long long lo = nums[0]; // @7
        long long hi = nums[0]; // @8
        for (int x : nums) { // @9
            lo = min(lo, (long long) x); // @10
            hi = max(hi, (long long) x); // @11
        }
        while (lo < hi) { // @13
            long long mid = lo + (hi - lo) / 2; // @14
            int count = 0; // @15
            for (int x : nums) { // @16
                if (x <= mid) { // @17
                    ++count; // @18
                }
            }
            if (2 * count >= n) { // @21
                hi = mid; // @22
            } else { // @23
                lo = mid + 1; // @24
            }
        }
        long long total = 0; // @27
        for (int i = 0; i < n; ++i) { // @28
            total += abs(lo - nums[i]); // @29
        }
        return total; // @31
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,48);
return s.minMoves2(a);
