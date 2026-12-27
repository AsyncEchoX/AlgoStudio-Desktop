class Solution {
public:
    int lengthOfLIS(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> tails(n); // @7
        vector<int> idx(n), prev(n); // @8
        int size = 0; // @9
        for (int i = 0; i < n; ++i) { // @10
            int x = nums[i]; // @11
            int left = 0, right = size; // @12
            while (left < right) { // @13
                int mid = left + (right - left) / 2; // @14
                if (tails[mid] < x) { // @15
                    left = mid + 1; // @16
                } else { // @17
                    right = mid; // @18
                }
            }
            prev[i] = left == 0 ? -1 : idx[left - 1]; // @21
            tails[left] = x; // @22
            idx[left] = i; // @23
            if (left == size) ++size; // @24
        }
        vector<int> sequence; // @26
        int at = size == 0 ? -1 : idx[size - 1]; // @27
        while (at >= 0) { // @28
            sequence.push_back(nums[at]); // @29
            at = prev[at]; // @30
        }
        reverse(sequence.begin(), sequence.end()); // @32
        return size; // @33
    }
};
%%
auto nums = in.ints();
in.check(nums.size() <= 60, "最多演示 60 个值");
return s.lengthOfLIS(nums);
