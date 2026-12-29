class Solution {
public:
    bool checkPossibility(vector<int>& nums) { // @5

        bool used = false; // @7
        for (int i=1;i<int(nums.size());i++) { // @8
            if (nums[i-1]>nums[i]) { // @9
                if (used) { // @10
                    return false; // @11
                }
                used = true; // @13
                if (i==1 || nums[i-2]<=nums[i]) { // @14
                    nums[i-1] = nums[i]; // @15
                } else { // @16
                    nums[i] = nums[i-1]; // @17
                }
            }
        }
        return true; // @21
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=20,"数量应为 1 至 20 项。");
for(int x:a) in.range(x,-100000,100000);
return s.checkPossibility(a);
