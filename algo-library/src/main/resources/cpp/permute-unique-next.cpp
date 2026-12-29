class Solution {
public:
    vector<vector<int>> permuteUnique(vector<int>& nums) { // @5
        sort(nums.begin(), nums.end()); // @6
        vector<vector<int>> ans = vector<vector<int>>(); // @7
        while (true) { // @8
            ans.push_back(nums); // @9
            int i = int(nums.size()) - 2; // @10
            while (i >= 0 && nums[i] >= nums[i + 1]) { // @11
                i -= 1; // @12
            }
            if (i < 0) { // @14
                break; // @15
            }
            int j = int(nums.size()) - 1; // @17
            while (nums[j] <= nums[i]) { // @18
                j -= 1; // @19
            }
            int saved = nums[i]; // @21
            nums[i] = nums[j]; // @22
            nums[j] = saved; // @23
            int left = i + 1; // @24
            int right = int(nums.size()) - 1; // @25
            while (left < right) { // @26
                int value = nums[left]; // @27
                nums[left] = nums[right]; // @28
                nums[right] = value; // @29
                left += 1; // @30
                right -= 1; // @31
            }
        }
        return ans; // @34
    }
};
%%
auto nums = in.ints();
in.check(int(nums.size()) <= 5, "最多演示五个数字。"s);
return s.permuteUnique(nums);
