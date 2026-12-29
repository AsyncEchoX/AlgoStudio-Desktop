class Solution {
public:
    int triangleNumber(vector<int>& nums) { // @5
        sort(nums.begin(), nums.end()); // @6
        int count = 0; // @7
        for (int i = 0; i < int(nums.size()); ++i) { // @8
            for (int j = i + 1; j < int(nums.size()); ++j) { // @9
                int left = j + 1; // @10
                int right = int(nums.size()); // @11
                while (left < right) { // @12
                    int mid = (left + right) / 2; // @13
                    if (nums[mid] < nums[i] + nums[j]) { // @14
                        left = mid + 1; // @15
                    } else { // @16
                        right = mid; // @17
                    }
                }
                count += left - j - 1; // @20
            }
        }
        return count; // @23
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 32, "nums 长度应在 0 到 32 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 100000, "nums 每个值应在 0 至 100000 之间。"s);
}
return s.triangleNumber(nums);
