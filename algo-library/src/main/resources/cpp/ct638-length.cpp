class Solution {
public:
    int combinationSum4(const vector<int>& nums, int target) { // @5
        int n = int(nums.size()); // @6
        vector<int> prev(target + 1); // @7
        prev[0] = 1; // @8
        int total = 0; // @9
        for (int size = 1; size <= target; ++size) { // @10
            vector<int> next(target + 1); // @11
            for (int s = 0; s < target; ++s) { // @12
                if (prev[s] > 0) { // @13
                    for (int i = 0; i < n; ++i) { // @14
                        int value = s + nums[i]; // @15
                        if (value <= target) { // @16
                            next[value] += prev[s]; // @17
                        }
                    }
                }
            }
            total += next[target]; // @22
            prev.swap(next); // @23
        }
        return total; // @25
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,8);
for(int z:a) in.range(z,1,100);
int b=in.range(in.num(),1,25);
in.check(set<int>(a.begin(),a.end()).size()==a.size(),"候选数必须不同。");
return s.combinationSum4(a, b);
