class Solution {
public:
    int minDifference(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        if (n <= 4) { // @7
            return 0; // @8
        }
        int best = 2000000000; // @10
        vector<int> a = nums; // @11
        sort(a.begin(), a.end()); // @12
        for (int left = 0; left <= 3; ++left) { // @13
            int right = n - 4 + left; // @14
            int gap = a[right] - a[left]; // @15
            best = min(best, gap); // @16
        }
        return best; // @18
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,-1000000000,1000000000);
return s.minDifference(a);
