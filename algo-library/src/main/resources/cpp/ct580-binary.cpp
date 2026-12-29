class Solution {
public:
    bool search(vector<int>& nums, int target) { // @5
        int n = int(nums.size()); // @6
        int left = 0; // @7
        int right = n - 1; // @8
        while (left <= right) { // @9
            int mid = (left + right) / 2; // @10
            if (nums[mid] == target) { // @11
                return true; // @12
            }
            if (nums[left] == nums[mid]) { // @14
                left += 1; // @15
                continue; // @16
            }
            if (nums[left] < nums[mid]) { // @18
                if (nums[left] <= target && target < nums[mid]) { // @19
                    right = mid - 1; // @20
                }
                else { // @22
                    left = mid + 1; // @23
                }
            }
            else { // @26
                if (nums[mid] < target && target <= nums[right]) { // @27
                    left = mid + 1; // @28
                }
                else { // @30
                    right = mid - 1; // @31
                }
            }
        }
        return false; // @35
    }
};
%%
auto a = in.ints();
int n = in.range(int(a.size()), 1, 64);
int drops = 0;
for (int i = 0; i < n; ++i) if (a[i] > a[(i+1)%n]) ++drops;
in.check(drops <= 1, "需要非递减数组的循环移动结果。");
return s.search(a, in.num());
