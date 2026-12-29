class Solution {
public:
    int maxWidthRamp(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> order(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            order[i] = i; // @9
        }
        sort(order.begin(), order.end(), [&](int a, int b) { return nums[a] == nums[b] ? a < b : nums[a] < nums[b]; }); // @11
        int first = n; // @12
        int best = 0; // @13
        for (int k = 0; k < n; ++k) { // @14
            int j = order[k]; // @15
            if (first < j) { // @16
                best = max(best, j - first); // @17
            }
            first = min(first, j); // @19
        }
        return best; // @21
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),2,100);
for(int z:a) in.range(z,0,50000);
return s.maxWidthRamp(a);
