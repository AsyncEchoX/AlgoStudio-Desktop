class Solution {
public:
    int getMaxLen(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int pos = 0; // @7
        int neg = 0; // @8
        int best = 0; // @9
        for (int i = 0; i < n; ++i) { // @10
            int p = 0; // @11
            int q = 0; // @12
            if (nums[i] > 0) { // @13
                p = pos + 1; // @14
                if (neg > 0) { // @15
                    q = neg + 1; // @16
                }
            }
            if (nums[i] < 0) { // @19
                q = pos + 1; // @20
                if (neg > 0) { // @21
                    p = neg + 1; // @22
                }
            }
            pos = p; // @25
            neg = q; // @26
            best = max(best, pos); // @27
        }
        return best; // @29
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
return s.getMaxLen(a);
