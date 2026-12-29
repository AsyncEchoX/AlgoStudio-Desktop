class Solution {
public:
    int maxChunksToSorted(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> stack; // @7
        for (int i = 0; i < n; ++i) { // @8
            int x = nums[i]; // @9
            int high = x; // @10
            while (!stack.empty() && stack.back() > x) { // @11
                high = max(high,stack.back()); stack.pop_back(); // @12
            }
            stack.push_back(high); // @14
        }
        return int(stack.size()); // @16
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=18,"数据尺寸无效。");
for(int x:a) in.range(x,0,17);
in.check(set<int>(a.begin(),a.end()).size()==a.size() && *max_element(a.begin(),a.end())<int(a.size()),"必须为零起始排列。");
return s.maxChunksToSorted(a);
