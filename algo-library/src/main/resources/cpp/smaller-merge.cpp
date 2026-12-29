class Solution {
public:
    vector<int> countSmaller(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> order = vector<int>(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            order[i] = i; // @9
        }
        vector<int> buffer = vector<int>(n); // @11
        vector<int> answer = vector<int>(n); // @12
        combine(nums, order, buffer, answer, 0, n); // @13
        return answer; // @14
    }

    void combine(vector<int>& nums, vector<int>& order, vector<int>& buffer, vector<int>& answer, int left, int right) { // @17
        if (right - left <= 1) { // @18
            return; // @19
        }
        int mid = (left + right) / 2; // @21
        combine(nums, order, buffer, answer, left, mid); // @22
        combine(nums, order, buffer, answer, mid, right); // @23
        int i = left; // @24
        int j = mid; // @25
        for (int k = left; k < right; ++k) { // @26
            if (i < mid && (j >= right || nums[order[i]] <= nums[order[j]])) { // @27
                answer[order[i]] += j - mid; // @28
                buffer[k] = order[i]; // @29
                i += 1; // @30
            } else { // @31
                buffer[k] = order[j]; // @32
                j += 1; // @33
            }
        }
        for (int k = left; k < right; ++k) { // @36
            order[k] = buffer[k]; // @37
        }
        return; // @39
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 48, "nums 长度应在 0 到 48 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.countSmaller(nums);
