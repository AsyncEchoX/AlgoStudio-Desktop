class Solution {
public:
    int maxRotateFunction(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int sum = 0; // @7
        int score = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            sum += nums[i]; // @10
            score += nums[i] * i; // @11
        }
        int best = score; // @13
        for (int k = 1; k < n; ++k) { // @14
            int last = nums[n - k]; // @15
            score += sum - n * last; // @16
            best = max(best, score); // @17
        }
        return best; // @19
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,48);
for(int z:a) in.range(z,-100,100);
return s.maxRotateFunction(a);
