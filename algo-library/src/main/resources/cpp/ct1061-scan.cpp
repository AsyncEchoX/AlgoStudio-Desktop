class Solution {
public:
    vector<int> runningSum(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> ans(n); // @7
        int sum = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            sum += nums[i]; // @10
            ans[i] = sum; // @11
        }
        return ans; // @13
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,-1000000,1000000);
return s.runningSum(a);
