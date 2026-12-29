class Solution {
public:
    bool isGoodArray(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int rest = nums[0]; // @7
        int d = 2; // @8
        while (rest > 1) { // @9
            if (d > rest / d) { // @10
                d = rest; // @11
            }
            if (rest % d == 0) { // @13
                int prime = d; // @14
                bool common = true; // @15
                for (int i = 1; i < n; ++i) { // @16
                    if (nums[i] % prime != 0) { // @17
                        common = false; // @18
                        break; // @19
                    }
                }
                if (common) { // @22
                    return false; // @23
                }
                while (rest % prime == 0) { // @25
                    rest /= prime; // @26
                }
            }
            ++d; // @29
        }
        return true; // @31
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,1,1000000000);
return s.isGoodArray(a);
