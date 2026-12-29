class Solution {
public:
    vector<int> findDisappearedNumbers(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        for (int i = 0; i < n; ++i) { // @7
            while (nums[i] != nums[nums[i] - 1]) { // @8
                int j = nums[i] - 1; // @9
                int temp = nums[i]; // @10
                nums[i] = nums[j]; // @11
                nums[j] = temp; // @12
            }
        }
        vector<int> out; // @15
        for (int i = 0; i < n; ++i) { // @16
            if (nums[i] != i + 1) { // @17
                out.push_back(i + 1); // @18
            }
        }
        return out; // @21
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=32,"数据尺寸无效。");
for(int x:a) in.range(x,1,32);
for(int x:a) in.range(x,1,a.size());
return s.findDisappearedNumbers(a);
