class Solution {
public:
    int getMaxLen(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> first = {-1, n}; // @7
        int state = 0; // @8
        int best = 0; // @9
        for (int i = 0; i < n; ++i) { // @10
            if (nums[i] == 0) { // @11
                state = 0; // @12
                first[0] = i; // @13
                first[1] = n; // @14
            } else { // @15
                if (nums[i] < 0) { // @16
                    state = 1 - state; // @17
                }
                if (first[state] == n) { // @19
                    first[state] = i; // @20
                } else { // @21
                    best = max(best, i - first[state]); // @22
                }
            }
        }
        return best; // @26
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
return s.getMaxLen(a);
