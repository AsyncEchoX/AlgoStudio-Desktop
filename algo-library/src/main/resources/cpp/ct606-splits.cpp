class Solution {
public:
    double largestSumOfAverages(const vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        double best = 0.0; // @7
        for (int mask = 0; mask < (1 << (n - 1)); ++mask) { // @8
            if (popcount(unsigned(mask)) < k) { // @9
                int left = 0; // @10
                double score = 0.0; // @11
                double sum = 0.0; // @12
                for (int i = 0; i < n; ++i) { // @13
                    sum += nums[i]; // @14
                    if (i == n - 1 || (mask & (1 << i)) != 0) { // @15
                        score += sum / (i - left + 1); // @16
                        left = i + 1; // @17
                        sum = 0.0; // @18
                    }
                }
                best = max(best, score); // @21
            }
        }
        return best; // @24
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,10);
for(int z:a) in.range(z,1,10000);
int b=in.range(in.num(),1,10);
in.range(b,1,int(a.size()));
return s.largestSumOfAverages(a, b);
