class Solution {
public:
    vector<int> smallestK(vector<int>& nums, int k) { // @5
        if (k == 0) { // @6
            return vector<int>(0); // @7
        }
        int left = 0; // @9
        int right = int(nums.size()); // @10
        while (left < right) { // @11
            int pivot = nums[(left + right) / 2]; // @12
            int low = left; // @13
            int high = right; // @14
            int i = left; // @15
            while (i < high) { // @16
                if (nums[i] < pivot) { // @17
                    int tmp = nums[i]; // @18
                    nums[i] = nums[low]; // @19
                    nums[low] = tmp; // @20
                    low += 1; // @21
                    i += 1; // @22
                } else { // @23
                    if (nums[i] > pivot) { // @24
                        high -= 1; // @25
                        int tmp = nums[i]; // @26
                        nums[i] = nums[high]; // @27
                        nums[high] = tmp; // @28
                    } else { // @29
                        i += 1; // @30
                    }
                }
            }
            if (low <= k && k <= high) { // @34
                break; // @35
            }
            if (k < low) { // @37
                right = low; // @38
            } else { // @39
                left = high; // @40
            }
        }
        return vector<int>(nums.begin() + 0, nums.begin() + k); // @43
    }
};
%%
auto nums = in.ints();
auto k = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 48, "nums 长度应在 0 到 48 之间。"s);
for (int item : nums) {
    in.check(-10000 <= item && item <= 10000, "nums 每个值应在 -10000 至 10000 之间。"s);
}
in.check(0 <= k && k <= int(nums.size()), "k 应在 0 与数组长度之间。"s);
auto out = s.smallestK(nums, k);
sort(out.begin(),out.end());
return out;
