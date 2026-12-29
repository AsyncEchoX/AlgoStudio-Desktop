class Solution {
public:
    bool containsNearbyDuplicate(vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        unordered_set<int> window; // @7
        for (int i = 0; i < n; ++i) { // @8
            if (i > k) { // @9
                window.erase(nums[i-k-1]); // @10
            }
            if (window.contains(nums[i])) { // @12
                return true; // @13
            }
            window.insert(nums[i]); // @15
        }
        return false; // @17
    }
};
%%
auto a=in.ints();
in.check(!a.empty() && a.size()<=40,"长度无效。");
return s.containsNearbyDuplicate(a,in.range(in.num(),0,100000));
