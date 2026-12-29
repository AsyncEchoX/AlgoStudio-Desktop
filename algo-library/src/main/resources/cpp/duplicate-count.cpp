class Solution {
public:
    int findDuplicate(vector<int>& nums) { // @5
        int left = 1; // @6
        int right = int(nums.size()) - 1; // @7
        while (left < right) { // @8
            int mid = (left + right) / 2; // @9
            int count = 0; // @10
            for (int num : nums) { // @11
                if (num <= mid) { // @12
                    count += 1; // @13
                }
            }
            if (count > mid) { // @16
                right = mid; // @17
            } else { // @18
                left = mid + 1; // @19
            }
        }
        return left; // @22
    }
};
%%
auto nums = in.ints();
in.check(int(nums.size()) >= 2, "至少需要两个数。"s);
return s.findDuplicate(nums);
