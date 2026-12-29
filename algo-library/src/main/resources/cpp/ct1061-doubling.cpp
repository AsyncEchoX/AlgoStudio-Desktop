class Solution {
public:
    vector<int> runningSum(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> ans = nums; // @7
        int width = 1; // @8
        while (width < n) { // @9
            for (int i = n - 1; i >= width; --i) { // @10
                ans[i] += ans[i - width]; // @11
            }
            width *= 2; // @13
        }
        return ans; // @15
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,-1000000,1000000);
return s.runningSum(a);
