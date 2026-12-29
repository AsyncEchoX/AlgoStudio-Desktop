class Solution {
public:
    int subarraysWithKDistinct(vector<int>& nums, int k) { // @5
        unordered_map<int, int> freq = unordered_map<int, int>(); // @6
        int left = 0; // @7
        int extra = 0; // @8
        int result = 0; // @9
        for (int value : nums) { // @10
            freq[value] = (freq.contains(value) ? freq.at(value) : 0) + 1; // @11
            while (int(freq.size()) > k) { // @12
                int drop = nums[left]; // @13
                freq[drop] -= 1; // @14
                if (freq[drop] == 0) { // @15
                    freq.erase(drop); // @16
                }
                left += 1; // @18
                extra = 0; // @19
            }
            while (freq[nums[left]] > 1) { // @21
                freq[nums[left]] -= 1; // @22
                left += 1; // @23
                extra += 1; // @24
            }
            if (int(freq.size()) == k) { // @26
                result += extra + 1; // @27
            }
        }
        return result; // @30
    }
};
%%
auto nums = in.ints();
auto k = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 48, "nums 长度应在 0 到 48 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
in.check(1 <= k && k <= 64, "k 取值为 1 至 64。"s);
return s.subarraysWithKDistinct(nums, k);
