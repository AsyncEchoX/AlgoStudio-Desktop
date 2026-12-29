class Solution {
public:
    vector<int> countSmaller(vector<int>& nums) { // @5
        vector<int> ordered = nums; // @6
        sort(ordered.begin(), ordered.end()); // @7
        int n = int(nums.size()); // @8
        vector<int> bit = vector<int>(n + 1); // @9
        vector<int> answer = vector<int>(n); // @10
        for (int i = n - 1; i > -1; --i) { // @11
            int left = 0; // @12
            int right = n; // @13
            while (left < right) { // @14
                int mid = (left + right) / 2; // @15
                if (ordered[mid] < nums[i]) { // @16
                    left = mid + 1; // @17
                } else { // @18
                    right = mid; // @19
                }
            }
            int j = left; // @22
            while (j > 0) { // @23
                answer[i] += bit[j]; // @24
                j -= j & -j; // @25
            }
            j = left + 1; // @27
            while (j <= n) { // @28
                bit[j] += 1; // @29
                j += j & -j; // @30
            }
        }
        return answer; // @33
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 48, "nums 长度应在 0 到 48 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.countSmaller(nums);
