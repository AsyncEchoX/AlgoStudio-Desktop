class Solution {
public:
    void sortNatural(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        for (int i = 0; i < n; ++i) { // @7
            while (nums[i] != i + 1) { // @8
                int value = nums[i]; // @9
                int j = value - 1; // @10
                nums[i] = nums[j]; // @11
                nums[j] = value; // @12
            }
        }
        return; // @15
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,1,100);
in.check(set<int>(a.begin(),a.end()).size()==a.size(),"元素不能重复。"); for(int x:a) in.range(x,1,int(a.size()));
s.sortNatural(a); return a;
