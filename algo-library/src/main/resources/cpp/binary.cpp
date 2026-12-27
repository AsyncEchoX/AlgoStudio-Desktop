class Solution {
public:
    int search(const vector<int>& nums, int target) { // @5 引用传入有序数组，只读访问，避免按值复制
        int left = 0, right = int(nums.size()); // @6
        while (left < right) { // @7
            int mid = left + (right - left) / 2; // @8
            if (nums[mid] < target) { // @9
                left = mid + 1; // @10
            } else { // @11
                right = mid; // @12
            }
        }
        return left < int(nums.size()) && nums[left] == target ? left : -1; // @15
    }
};
%%
auto a = in.ints();
in.check(is_sorted(a.begin(), a.end()), "二分查找需要非递减数组");
return s.search(a, in.num());
