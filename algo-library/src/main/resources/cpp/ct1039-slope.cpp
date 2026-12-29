class Solution {
public:
    vector<int> getSumAbsoluteDifferences(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> ans(n); // @7
        for (int i = 1; i < n; ++i) { // @8
            ans[0] += nums[i] - nums[0]; // @9
        }
        for (int i = 1; i < n; ++i) { // @11
            int gap = nums[i] - nums[i - 1]; // @12
            int delta = (2 * i - n) * gap; // @13
            ans[i] = ans[i - 1] + delta; // @14
        }
        return ans; // @16
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,1,10000);
in.check(is_sorted(a.begin(),a.end()),"数组应非递减。");
return s.getSumAbsoluteDifferences(a);
