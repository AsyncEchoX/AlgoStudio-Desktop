class Solution {
public:
    bool search(vector<int>& nums, int target) { // @5
        int n = int(nums.size()); // @6
        for (int i = 0; i < n; ++i) { // @7
            if (nums[i] == target) { // @8
                return true; // @9
            }
        }
        return false; // @12
    }
};
%%
auto a = in.ints();
int n = in.range(int(a.size()), 1, 64);
int drops = 0;
for (int i = 0; i < n; ++i) if (a[i] > a[(i+1)%n]) ++drops;
in.check(drops <= 1, "需要非递减数组的循环移动结果。");
return s.search(a, in.num());
