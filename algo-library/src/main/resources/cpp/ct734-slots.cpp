class Solution {
public:
    int numberOfSubarrays(const vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        vector<int> pos(n + 2); // @7
        pos[0] = -1; // @8
        int count = 0; // @9
        for (int i = 0; i < n; ++i) { // @10
            if (nums[i] % 2 == 1) { // @11
                ++count; // @12
                pos[count] = i; // @13
            }
        }
        pos[count + 1] = n; // @16
        int total = 0; // @17
        for (int i = 1; i <= count - k + 1; ++i) { // @18
            int left = pos[i] - pos[i - 1]; // @19
            int right = pos[i + k] - pos[i + k - 1]; // @20
            total += left * right; // @21
        }
        return total; // @23
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,1,1000000);
int b=in.range(in.num(),1,64);
in.range(b,1,int(a.size()));
return s.numberOfSubarrays(a, b);
