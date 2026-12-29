class Solution {
public:
    int findLHS(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int best = 0; // @7
        vector<int> a = nums; // @8
        sort(a.begin(), a.end()); // @9
        int left = 0; // @10
        for (int r = 0; r < n; ++r) { // @11
            while (a[r] - a[left] > 1) { // @12
                ++left; // @13
            }
            if (a[r] - a[left] == 1) { // @15
                best = max(best, r - left + 1); // @16
            }
        }
        return best; // @19
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,60);
for(int z:a) in.range(z,-1000000000,1000000000);
return s.findLHS(a);
