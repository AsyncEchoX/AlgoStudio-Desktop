class Solution {
public:
    void sortNatural(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        for (int start = 0; start < n; ++start) { // @7
            if (nums[start] != start + 1) { // @8
                int carry = nums[start]; // @9
                int pos = -1; // @10
                while (pos != start) { // @11
                    pos = carry - 1; // @12
                    int old = nums[pos]; // @13
                    nums[pos] = carry; // @14
                    carry = old; // @15
                }
            }
        }
        return; // @19
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,1,100);
in.check(set<int>(a.begin(),a.end()).size()==a.size(),"元素不能重复。"); for(int x:a) in.range(x,1,int(a.size()));
s.sortNatural(a); return a;
