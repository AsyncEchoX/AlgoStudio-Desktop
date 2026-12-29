class Solution {
public:
    int maxWidthRamp(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> stack(n); // @7
        int top = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            if (top == 0 || nums[i] < nums[stack[top - 1]]) { // @10
                stack[top] = i; // @11
                ++top; // @12
            }
        }
        int best = 0; // @15
        for (int j = n - 1; j >= 0; --j) { // @16
            while (top > 0 && nums[stack[top - 1]] <= nums[j]) { // @17
                --top; // @18
                int i = stack[top]; // @19
                best = max(best, j - i); // @20
            }
        }
        return best; // @23
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),2,100);
for(int z:a) in.range(z,0,50000);
return s.maxWidthRamp(a);
