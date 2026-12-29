class Solution {
public:
    int reversePairs(vector<int>& nums) { // @5
        vector<int> ordered = nums; // @6
        sort(ordered.begin(), ordered.end()); // @7
        int n = int(nums.size()); // @8
        vector<int> tree = vector<int>(n + 1); // @9
        int total = 0; // @10
        for (int i = n - 1; i > -1; --i) { // @11
            int left = 0; // @12
            int right = n; // @13
            while (left < right) { // @14
                int mid = (left + right) / 2; // @15
                if (ordered[mid] < nums[i]) { // @16
                    left = mid + 1; // @17
                } else { // @18
                    right = mid; // @19
                }
            }
            int p = left; // @22
            while (p > 0) { // @23
                total += tree[p]; // @24
                p -= p & -p; // @25
            }
            p = left + 1; // @27
            while (p <= n) { // @28
                tree[p] += 1; // @29
                p += p & -p; // @30
            }
        }
        return total; // @33
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.reversePairs(nums);
