class Solution {
public:
    int minIncrementForUnique(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int size = 100 + n; // @7
        vector<int> freq(size); // @8
        int total = 0; // @9
        for (int i = 0; i < n; ++i) { // @10
            ++freq[nums[i]]; // @11
        }
        for (int v = 0; v < size - 1; ++v) { // @13
            if (freq[v] > 1) { // @14
                int extra = freq[v] - 1; // @15
                freq[v] = 1; // @16
                freq[v + 1] += extra; // @17
                total += extra; // @18
            }
        }
        return total; // @21
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,48);
for(int z:a) in.range(z,0,100);
return s.minIncrementForUnique(a);
