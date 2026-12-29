class Solution {
public:
    vector<int> mergeSort(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> buffer = vector<int>(n); // @7
        int width = 1; // @8
        while (width < n) { // @9
            int start = 0; // @10
            while (start < n) { // @11
                int mid = std::min(n, start + width); // @12
                int end = std::min(n, mid + width); // @13
                int i = start; // @14
                int j = mid; // @15
                for (int k = start; k < end; ++k) { // @16
                    if (i < mid && (j >= end || nums[i] <= nums[j])) { // @17
                        buffer[k] = nums[i]; // @18
                        i += 1; // @19
                    } else { // @20
                        buffer[k] = nums[j]; // @21
                        j += 1; // @22
                    }
                }
                start = end; // @25
            }
            for (int p = 0; p < n; ++p) { // @27
                nums[p] = buffer[p]; // @28
            }
            width *= 2; // @30
        }
        return nums; // @32
    }
};
%%
auto nums = in.ints();
return s.mergeSort(nums);
