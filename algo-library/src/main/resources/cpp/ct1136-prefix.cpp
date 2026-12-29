class Solution {
public:
    double findMaxAverage(const vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        vector<long long> prefix(n + 1); // @7
        for (int i = 0; i < n; ++i) { // @8
            prefix[i + 1] = prefix[i] + nums[i]; // @9
        }
        long long best = prefix[k]; // @11
        for (int r = k + 1; r <= n; ++r) { // @12
            long long sum = prefix[r] - prefix[r - k]; // @13
            best = max(best, sum); // @14
        }
        return double(best) / k; // @16
    }
};
%%
auto a = in.ints();
in.check(!a.empty(), "数组必须非空");
int k = in.range(in.num(), 1, int(a.size()));
return s.findMaxAverage(a, k);
