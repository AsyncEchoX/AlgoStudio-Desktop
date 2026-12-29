class Solution {
public:
    vector<string> summaryRanges(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<string> out; // @7
        int first = 0; // @8
        while (first < n) { // @9
            int last = first; // @10
            while (last + 1 < n && 1LL * nums[last + 1] - nums[last] == 1) { // @11
                last += 1; // @12
            }
            string label = to_string(nums[first]); // @14
            if (first < last) { // @15
                label += "->" + to_string(nums[last]); // @16
            }
            out.push_back(label); // @18
            first = last + 1; // @19
        }
        return out; // @21
    }
};
%%
auto a=in.ints();
in.check(int(a.size()) <= 48,"数组长度过大。");
for(int i=1;i<int(a.size());i++)in.check(a[i-1]<a[i],"需要严格升序。");
return s.summaryRanges(a);
