class Solution {
public:
    int maximumGap(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        if (n < 2) { // @7
            return 0; // @8
        }
        int low = nums[0]; // @10
        int high = nums[0]; // @11
        for (int x : nums) { // @12
            low = std::min(low, x); // @13
            high = std::max(high, x); // @14
        }
        if (low == high) { // @16
            return 0; // @17
        }
        int width = (high - low + n - 2) / (n - 1); // @19
        vector<int> bottom = vector<int>(n); // @20
        vector<int> top = vector<int>(n); // @21
        fill(top.begin(), top.end(), -1); // @22
        for (int x : nums) { // @23
            int slot = (x - low) / width; // @24
            if (top[slot] < 0) { // @25
                bottom[slot] = x; // @26
            }
            bottom[slot] = std::min(bottom[slot], x); // @28
            top[slot] = std::max(top[slot], x); // @29
        }
        int last = low; // @31
        int gap = 0; // @32
        for (int i = 0; i < n; ++i) { // @33
            if (top[i] >= 0) { // @34
                gap = std::max(gap, bottom[i] - last); // @35
                last = top[i]; // @36
            }
        }
        return gap; // @39
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1000000000, "nums 每个值应在 0 至 1000000000 之间。"s);
}
return s.maximumGap(nums);
