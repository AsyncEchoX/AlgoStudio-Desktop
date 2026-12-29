class Solution {
public:
    int maxChunksToSorted(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int high = -1; // @7
        int count = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            high = max(high, nums[i]); // @10
            if (high == i) { // @11
                count += 1; // @12
            }
        }
        return count; // @15
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=18,"数据尺寸无效。");
for(int x:a) in.range(x,0,17);
in.check(set<int>(a.begin(),a.end()).size()==a.size() && *max_element(a.begin(),a.end())<int(a.size()),"必须为零起始排列。");
return s.maxChunksToSorted(a);
