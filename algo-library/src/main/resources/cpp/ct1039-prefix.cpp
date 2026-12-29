class Solution {
public:
    vector<int> getSumAbsoluteDifferences(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> ans(n); // @7
        int left = 0; // @8
        int right = 0; // @9
        for (int i = 0; i < n; ++i) { // @10
            right += nums[i]; // @11
        }
        for (int i = 0; i < n; ++i) { // @13
            right -= nums[i]; // @14
            int a = nums[i] * i - left; // @15
            int b = right - nums[i] * (n - i - 1); // @16
            ans[i] = a + b; // @17
            left += nums[i]; // @18
        }
        return ans; // @20
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,1,10000);
in.check(is_sorted(a.begin(),a.end()),"数组应非递减。");
return s.getSumAbsoluteDifferences(a);
