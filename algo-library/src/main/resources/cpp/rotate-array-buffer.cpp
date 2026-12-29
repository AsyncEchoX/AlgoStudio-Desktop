class Solution {
public:
    vector<int> rotate(vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        if (n == 0) { // @7
            return nums; // @8
        }
        k %= n; // @10
        vector<int> buffer = vector<int>(n); // @11
        for (int i = 0; i < n; ++i) { // @12
            int dest = (i + k) % n; // @13
            buffer[dest] = nums[i]; // @14
        }
        for (int i = 0; i < n; ++i) { // @16
            nums[i] = buffer[i]; // @17
        }
        return nums; // @19
    }
};
%%
auto nums = in.ints();
auto k = in.num();
in.check(k >= 0, "右移步数不能为负。"s);
return s.rotate(nums, k);
