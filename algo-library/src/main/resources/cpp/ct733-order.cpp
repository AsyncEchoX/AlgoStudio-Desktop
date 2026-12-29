class Solution {
public:
    vector<int> smallerNumbersThanCurrent(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> ans(n); // @7
        vector<int> a = nums; // @8
        sort(a.begin(), a.end()); // @9
        for (int i = 0; i < n; ++i) { // @10
            int lo = 0; // @11
            int hi = n; // @12
            while (lo < hi) { // @13
                int mid = (lo + hi) / 2; // @14
                if (a[mid] < nums[i]) { // @15
                    lo = mid + 1; // @16
                } else { // @17
                    hi = mid; // @18
                }
            }
            ans[i] = lo; // @21
        }
        return ans; // @23
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),2,64);
for(int z:a) in.range(z,0,100);
return s.smallerNumbersThanCurrent(a);
