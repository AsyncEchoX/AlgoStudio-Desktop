class Solution {
public:
    int smallestRangeII(const vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        vector<int> a = nums; // @7
        sort(a.begin(), a.end()); // @8
        int best = a[n - 1] - a[0]; // @9
        for (int i = 1; i < n; ++i) { // @10
            int low = min(a[0] + k, a[i] - k); // @11
            int high = max(a[i - 1] + k, a[n - 1] - k); // @12
            best = min(best, high - low); // @13
        }
        return best; // @15
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,10);
for(int z:a) in.range(z,0,10000);
int b=in.range(in.num(),0,10000);
return s.smallestRangeII(a, b);
