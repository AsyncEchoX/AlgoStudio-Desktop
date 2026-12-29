class Solution {
public:
    bool containsDuplicate(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        unordered_set<int> seen; // @7
        for (int i = 0; i < n; ++i) { // @8
            if (seen.contains(nums[i])) { // @9
                return true; // @10
            }
            seen.insert(nums[i]); // @12
        }
        return false; // @14
    }
};
%%
auto a = in.ints();
in.range(int(a.size()), 1, 64);
return s.containsDuplicate(a);
