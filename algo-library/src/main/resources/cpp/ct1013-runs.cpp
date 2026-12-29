class Solution {
public:
    bool isPossible(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int one = 0; // @7
        int two = 0; // @8
        int many = 0; // @9
        int i = 0; // @10
        while (i < n) { // @11
            int j = i + 1; // @12
            while (j < n && nums[j] == nums[i]) { // @13
                ++j; // @14
            }
            if (i > 0 && nums[i] != nums[i - 1] + 1) { // @16
                if (one + two > 0) { // @17
                    return false; // @18
                }
                many = 0; // @20
            }
            int free = j - i - one - two; // @22
            if (free < 0) { // @23
                return false; // @24
            }
            int extend = min(free, many); // @26
            many = two + extend; // @27
            two = one; // @28
            one = free - extend; // @29
            i = j; // @30
        }
        return one + two == 0; // @32
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,-1000,1000);
in.check(is_sorted(a.begin(),a.end()),"数组应非递减。");
return s.isPossible(a);
