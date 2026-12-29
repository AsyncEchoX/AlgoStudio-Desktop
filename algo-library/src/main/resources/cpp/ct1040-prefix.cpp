class Solution {
public:
    bool isIdealPermutation(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int high = nums[0]; // @7
        for (int j = 2; j < n; ++j) { // @8
            high = max(high, nums[j - 2]); // @9
            if (high > nums[j]) { // @10
                return false; // @11
            }
        }
        return true; // @14
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,0,99);
in.check(set<int>(a.begin(),a.end()).size()==a.size(),"元素不能重复。"); for(int x:a) in.range(x,0,int(a.size())-1);
return s.isIdealPermutation(a);
