class Solution {
public:
    int fixedPoint(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        for (int i = 0; i < n; ++i) { // @7
            if (nums[i] == i) { // @8
                return i; // @9
            }
            if (nums[i] > i) { // @11
                break; // @12
            }
        }
        return -1; // @15
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=48,"数据尺寸无效。");
for(int x:a) in.range(x,-2147483648,2147483647);
for(int i=1;i<int(a.size());i++)in.check(a[i]>a[i-1],"需要严格递增。");
return s.fixedPoint(a);
