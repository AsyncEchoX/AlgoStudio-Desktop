class Solution {
public:
    vector<int> sortArray(vector<int>& nums) { // @5
        if (int(nums.size()) < 2) { // @6
            return nums; // @7
        }
        vector<int> buffer = vector<int>(int(nums.size())); // @9
        for (int shift = 0; shift < 32; shift += 4) { // @10
            vector<int> counts = vector<int>(16); // @11
            for (int x : nums) { // @12
                int key = static_cast<int>(static_cast<long long>(x) + 2147483648LL >> shift & 15); // @13
                counts[key] += 1; // @14
            }
            for (int i = 1; i < 16; ++i) { // @16
                counts[i] += counts[i - 1]; // @17
            }
            for (int i = int(nums.size()) - 1; i > -1; --i) { // @19
                int key = static_cast<int>(static_cast<long long>(nums[i]) + 2147483648LL >> shift & 15); // @20
                counts[key] -= 1; // @21
                buffer[counts[key]] = nums[i]; // @22
            }
            for (int i = 0; i < int(nums.size()); ++i) { // @24
                nums[i] = buffer[i]; // @25
            }
        }
        return nums; // @28
    }
};
%%
auto nums = in.ints();
in.check(int(nums.size()) <= 80, "演示最多 80 项。"s);
return s.sortArray(nums);
