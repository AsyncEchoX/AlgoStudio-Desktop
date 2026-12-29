class Solution {
public:
    vector<int> smallerNumbersThanCurrent(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> ans(n); // @7
        vector<int> less(102); // @8
        for (int i = 0; i < n; ++i) { // @9
            int p = nums[i] + 1; // @10
            ++less[p]; // @11
        }
        for (int x = 1; x <= 101; ++x) { // @13
            less[x] += less[x - 1]; // @14
        }
        for (int i = 0; i < n; ++i) { // @16
            ans[i] = less[nums[i]]; // @17
        }
        return ans; // @19
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),2,64);
for(int z:a) in.range(z,0,100);
return s.smallerNumbersThanCurrent(a);
