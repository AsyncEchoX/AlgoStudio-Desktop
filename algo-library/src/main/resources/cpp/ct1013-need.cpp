class Solution {
public:
    bool isPossible(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int base = nums[0]; // @7
        int size = nums[n - 1] - base + 4; // @8
        vector<int> freq(size); // @9
        vector<int> need(size); // @10
        for (int i = 0; i < n; ++i) { // @11
            ++freq[nums[i] - base]; // @12
        }
        for (int i = 0; i < n; ++i) { // @14
            int x = nums[i] - base; // @15
            if (freq[x] > 0) { // @16
                --freq[x]; // @17
                if (need[x] > 0) { // @18
                    --need[x]; // @19
                    ++need[x + 1]; // @20
                } else { // @21
                    if (freq[x + 1] == 0 || freq[x + 2] == 0) { // @22
                        return false; // @23
                    }
                    --freq[x + 1]; // @25
                    --freq[x + 2]; // @26
                    ++need[x + 3]; // @27
                }
            }
        }
        return true; // @31
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,-1000,1000);
in.check(is_sorted(a.begin(),a.end()),"数组应非递减。");
return s.isPossible(a);
