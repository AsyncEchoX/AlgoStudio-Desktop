class Solution {
public:
    bool canJump(const vector<int>& nums) { // @5
        int farthest = 0; // @6
        for (int i = 0; i < int(nums.size()); ++i) { // @7
            if (i > farthest) { // @8
                return false; // @9
            }
            farthest = max(farthest, i + nums[i]); // @11
            if (farthest >= int(nums.size()) - 1) { // @12
                return true; // @13
            }
        }
        return false; // @16
    }
};
%%
auto a = in.ints();
for (int x : a) in.range(x, 0, 1000000000);
return s.canJump(a);
