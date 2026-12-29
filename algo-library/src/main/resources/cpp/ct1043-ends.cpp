class Solution {
public:
    vector<int> sortTransformedArray(const vector<int>& nums, int a, int b, int c) { // @5
        int n = int(nums.size()); // @6
        vector<int> ans(n); // @7
        int l = 0; // @8
        int r = n - 1; // @9
        bool large = a >= 0; // @10
        for (int i = 0; i < n; ++i) { // @11
            int x = a * nums[l] * nums[l] + b * nums[l] + c; // @12
            int y = a * nums[r] * nums[r] + b * nums[r] + c; // @13
            int pos = i; // @14
            if (large) { // @15
                pos = n - 1 - i; // @16
            }
            if ((large && x >= y) || (a < 0 && x <= y)) { // @18
                ans[pos] = x; // @19
                ++l; // @20
            } else { // @21
                ans[pos] = y; // @22
                --r; // @23
            }
        }
        return ans; // @26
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
