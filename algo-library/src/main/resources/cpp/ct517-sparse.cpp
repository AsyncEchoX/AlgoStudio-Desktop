class Solution {
public:
    int deleteAndEarn(vector<int>& nums) { // @5
        vector<int> a = nums; // @6
        sort(a.begin(), a.end()); // @7
        int i = 0; // @8
        int prev = -1; // @9
        int take = 0; // @10
        int skip = 0; // @11
        while (i < int(a.size())) { // @12
            int x = a[i]; // @13
            int gain = 0; // @14
            while (i < int(a.size()) && a[i] == x) { // @15
                gain += x; // @16
                ++i; // @17
            }
            int best = max(take, skip); // @19
            take = gain + (x == prev + 1 ? skip : best); // @20
            skip = best; // @21
            prev = x; // @22
        }
        return max(take, skip); // @24
    }
};
%%
auto nums = in.ints();
in.range(int(nums.size()), 1, 64);
for (int x : nums) in.range(x, 1, 100);
return s.deleteAndEarn(nums);
