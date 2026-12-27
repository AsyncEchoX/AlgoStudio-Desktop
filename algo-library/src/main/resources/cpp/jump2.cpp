class Solution {
public:
    int jump(const vector<int>& nums) { // @5
        if (nums.empty()) { // @6
            return -1; // @7
        }
        int ans = 0; // @9
        int curEnd = 0; // @10
        int nextEnd = 0; // @11
        for (int i = 0; i < int(nums.size()) - 1; ++i) { // @12
            nextEnd = max(nextEnd, i + nums[i]); // @13
            if (i == curEnd) { // @14
                if (nextEnd == curEnd) { // @15
                    return -1; // @16
                }
                curEnd = nextEnd; // @18
                ++ans; // @19
            }
        }
        return ans; // @22
    }
};
%%
auto a = in.ints();
for (int x : a) in.range(x, 0, 1000000000);
return s.jump(a);
