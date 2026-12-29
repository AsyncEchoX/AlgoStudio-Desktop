class Solution {
public:
    vector<int> sortTransformedArray(const vector<int>& nums, int a, int b, int c) { // @5
        int n = int(nums.size()); // @6
        vector<int> ans(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            int x = nums[i]; // @9
            ans[i] = (a * x + b) * x + c; // @10
        }
        sort(ans.begin(), ans.end()); // @12
        return ans; // @13
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,-100,100);
int b=in.range(in.num(),-100,100);
int c=in.range(in.num(),-100,100);
int d=in.range(in.num(),-100,100);
in.check(is_sorted(a.begin(),a.end()),"数组应非递减。");
return s.sortTransformedArray(a, b, c, d);
