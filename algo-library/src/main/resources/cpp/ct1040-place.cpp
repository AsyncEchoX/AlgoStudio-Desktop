class Solution {
public:
    bool isIdealPermutation(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        for (int i = 0; i < n; ++i) { // @7
            int delta = nums[i] - i; // @8
            if (delta < -1 || delta > 1) { // @9
                return false; // @10
            }
        }
        return true; // @13
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,0,99);
in.check(set<int>(a.begin(),a.end()).size()==a.size(),"元素不能重复。"); for(int x:a) in.range(x,0,int(a.size())-1);
return s.isIdealPermutation(a);
