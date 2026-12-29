class Solution {
public:
    int shortestSubarray(vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        vector<long long> prefix = vector<long long>(n + 1); // @7
        vector<int> indices = vector<int>(); // @8
        int best = n + 1; // @9
        for (int i = 0; i < n + 1; ++i) { // @10
            if (i > 0) { // @11
                prefix[i] = prefix[i - 1] + nums[i - 1]; // @12
            }
            int low = 0; // @14
            int high = int(indices.size()); // @15
            while (low < high) { // @16
                int mid = (low + high) / 2; // @17
                if (prefix[indices[mid]] <= prefix[i] - k) { // @18
                    low = mid + 1; // @19
                } else { // @20
                    high = mid; // @21
                }
            }
            if (low > 0) { // @24
                best = std::min(best, i - indices[low - 1]); // @25
            }
            while (int(indices.size()) > 0 && prefix[indices.back()] >= prefix[i]) { // @27
                indices.pop_back(); // @28
            }
            indices.push_back(i); // @30
        }
        return best <= n ? best : -1; // @32
    }
};
%%
auto nums = in.ints();
auto k = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-100000 <= item && item <= 100000, "nums 每个值应在 -100000 至 100000 之间。"s);
}
in.check(1 <= k && k <= 1000000000, "k 取值为 1 至 1000000000。"s);
return s.shortestSubarray(nums, k);
