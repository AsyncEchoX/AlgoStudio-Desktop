class Solution {
public:
    bool checkPossibility(vector<int>& nums) { // @5

        int n = nums.size(); // @7
        for (int skip=0;skip<n;skip++) { // @8
            int prev = -1; // @9
            bool ok = true; // @10
            for (int i=0;i<n;i++) { // @11
                if (i!=skip) { // @12
                    if (prev>=0 && nums[prev]>nums[i]) { // @13
                        ok = false; // @14
                        break; // @15
                    }
                    prev = i; // @17
                }
            }
            if (ok) { // @20
                return true; // @21
            }
        }
        return false; // @24
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=20,"数量应为 1 至 20 项。");
for(int x:a) in.range(x,-100000,100000);
return s.checkPossibility(a);
