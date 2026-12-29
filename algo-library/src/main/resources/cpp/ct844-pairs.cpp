class Solution {
public:
    bool containsNearbyAlmostDuplicate(vector<int>& nums, int k, int t) { // @5
        int n = int(nums.size()); // @6
        for (int i = 0; i < n; ++i) { // @7
            int left = max(0, i - k); // @8
            for (int j = left; j < i; ++j) { // @9
                long long diff = abs((long long) nums[i] - nums[j]); // @10
                if (diff <= t) { // @11
                    return true; // @12
                }
            }
        }
        return false; // @16
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数据尺寸无效。");
for(int x:a) in.range(x,-2147483648,2147483647);
int k=in.range(in.num(),0,2147483647);
int t=in.range(in.num(),0,2147483647);
return s.containsNearbyAlmostDuplicate(a,k,t);
