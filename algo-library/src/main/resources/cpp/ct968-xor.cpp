class Solution {
public:
    vector<int> findErrorNums(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int mix = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            mix ^= nums[i] ^ (i + 1); // @9
        }
        int bit = mix & -mix; // @11
        int a = 0; // @12
        for (int i = 0; i < n; ++i) { // @13
            if ((nums[i] & bit) != 0) { // @14
                a ^= nums[i]; // @15
            }
            if (((i + 1) & bit) != 0) { // @17
                a ^= i + 1; // @18
            }
        }
        int b = mix ^ a; // @21
        for (int x : nums) { // @22
            if (x == a) { // @23
                return {a, b}; // @24
            }
        }
        return {b, a}; // @27
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=48,"数据尺寸无效。");
for(int x:a) in.range(x,1,48);
set<int> seen;for(int x:a)seen.insert(in.range(x,1,int(a.size())));in.check(seen.size()+1==a.size(),"需要恰好一个重复值。");
return s.findErrorNums(a);
