class Solution {
public:
    vector<int> findDisappearedNumbers(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        for (int i = 0; i < n; ++i) { // @7
            int j = abs(nums[i]) - 1; // @8
            nums[j] = -abs(nums[j]); // @9
        }
        vector<int> out; // @11
        for (int i = 0; i < n; ++i) { // @12
            if (nums[i] > 0) { // @13
                out.push_back(i + 1); // @14
            }
        }
        return out; // @17
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=32,"数据尺寸无效。");
for(int x:a) in.range(x,1,32);
for(int x:a) in.range(x,1,a.size());
return s.findDisappearedNumbers(a);
