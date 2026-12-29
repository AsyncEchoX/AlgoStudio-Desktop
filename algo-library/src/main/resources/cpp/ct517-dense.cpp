class Solution {
public:
    int deleteAndEarn(vector<int>& nums) { // @5
        int maxValue = 0; // @6
        for (int x : nums) { // @7
            maxValue = max(maxValue, x); // @8
        }
        vector<int> gain(maxValue + 1); // @10
        for (int x : nums) { // @11
            gain[x] += x; // @12
        }
        int older = 0; // @14
        int best = 0; // @15
        for (int x = 1; x <= maxValue; ++x) { // @16
            int next = max(best, older + gain[x]); // @17
            older = best; // @18
            best = next; // @19
        }
        return best; // @21
    }
};
%%
auto nums = in.ints();
in.range(int(nums.size()), 1, 64);
for (int x : nums) in.range(x, 1, 100);
return s.deleteAndEarn(nums);
