class Solution {
public:
    int numSubarrayBoundedMax(const vector<int>& nums, int left, int right) { // @5
        int n = int(nums.size()); // @6
        int total = 0; // @7
        int bad = -1; // @8
        int hit = -1; // @9
        for (int i = 0; i < n; ++i) { // @10
            if (nums[i] > right) { // @11
                bad = i; // @12
            }
            if (nums[i] >= left) { // @14
                hit = i; // @15
            }
            total += hit - bad; // @17
        }
        return total; // @19
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,0,1000000000);
int b=in.range(in.num(),0,1000000000);
int c=in.range(in.num(),0,1000000000);
in.check(b<=c,"下界不能超过上界。");
return s.numSubarrayBoundedMax(a, b, c);
