class Solution {
public:
    int maxSumDivThree(vector<int>& nums) { // @5
        vector<int> first = vector<int>{10000000, 10000000, 10000000}; // @6
        vector<int> second = first; // @7
        int total = 0; // @8
        for (int x : nums) { // @9
            total += x; // @10
            int r = x % 3; // @11
            if (x < first[r]) { // @12
                second[r] = first[r]; // @13
                first[r] = x; // @14
            } else { // @15
                if (x < second[r]) { // @16
                    second[r] = x; // @17
                }
            }
        }
        int remain = total % 3; // @21
        if (remain == 0) { // @22
            return total; // @23
        }
        int other = 3 - remain; // @25
        int cost = std::min(first[remain], first[other] + second[other]); // @26
        return total - cost; // @27
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(1 <= item && item <= 10000, "nums 每个值应在 1 至 10000 之间。"s);
}
return s.maxSumDivThree(nums);
