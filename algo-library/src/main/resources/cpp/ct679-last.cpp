class Solution {
public:
    bool containsNearbyDuplicate(vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        unordered_map<int,int> last; // @7
        for (int i = 0; i < n; ++i) { // @8
            int j = last.contains(nums[i]) ? last[nums[i]] : -1; // @9
            if (j >= 0 && i - j <= k) { // @10
                return true; // @11
            }
            last[nums[i]] = i; // @13
        }
        return false; // @15
    }
};
%%
auto a=in.ints();
in.check(!a.empty() && a.size()<=40,"长度无效。");
return s.containsNearbyDuplicate(a,in.range(in.num(),0,100000));
