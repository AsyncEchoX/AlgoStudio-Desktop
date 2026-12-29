class Solution {
public:
    int maxRotateFunction(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int best = 0; // @7
        for (int k = 0; k < n; ++k) { // @8
            int score = 0; // @9
            for (int i = 0; i < n; ++i) { // @10
                int pos = (i + k) % n; // @11
                score += nums[i] * pos; // @12
            }
            if (k == 0 || score > best) { // @14
                best = score; // @15
            }
        }
        return best; // @18
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,48);
for(int z:a) in.range(z,-100,100);
return s.maxRotateFunction(a);
