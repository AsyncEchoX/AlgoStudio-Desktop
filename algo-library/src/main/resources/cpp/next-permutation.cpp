class Solution {
public:
    void swap(vector<int>& a, int i, int j) { // @5 按引用交换两个下标位置的值
        int tmp = a[i]; // @6
        a[i] = a[j]; // @7
        a[j] = tmp; // @8
    }

    void nextPermutation(vector<int>& nums) { // @11
        int n = int(nums.size()); // @12
        if (n < 2) { // @13
            return; // @14
        }
        int i = n - 2; // @16
        while (i >= 0 && nums[i] >= nums[i+1]) { // @17
            --i; // @18
        }
        if (i >= 0) { // @20
            int j = n - 1; // @21
            while (nums[j] <= nums[i]) { // @22
                --j; // @23
            }
            swap(nums, i, j); // @25
        }
        for (int left = i + 1, right = n - 1; left < right; ++left, --right) { // @27
            swap(nums, left, right); // @28
        }
        return; // @30
    }
};
%%
auto a = in.ints();
s.nextPermutation(a);
return a;
