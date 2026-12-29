class Solution {
public:
    int subarraysWithKDistinct(vector<int>& nums, int k) { // @5
        int first = atMost(nums, k); // @6
        int second = atMost(nums, k - 1); // @7
        return first - second; // @8
    }

    int atMost(vector<int>& nums, int limit) { // @11
        unordered_map<int, int> freq = unordered_map<int, int>(); // @12
        int left = 0; // @13
        int count = 0; // @14
        for (int right = 0; right < int(nums.size()); ++right) { // @15
            int x = nums[right]; // @16
            freq[x] = (freq.contains(x) ? freq.at(x) : 0) + 1; // @17
            while (int(freq.size()) > limit) { // @18
                int drop = nums[left]; // @19
                freq[drop] -= 1; // @20
                if (freq[drop] == 0) { // @21
                    freq.erase(drop); // @22
                }
                left += 1; // @24
            }
            count += right - left + 1; // @26
        }
        return count; // @28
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
