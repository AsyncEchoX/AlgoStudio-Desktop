class Solution {
public:
    vector<string> summaryRanges(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<string> out; // @7
        int first = 0; // @8
        while (first < n) { // @9
            int lo = first + 1; // @10
            int hi = n; // @11
            while (lo < hi) { // @12
                int mid = (lo + hi) / 2; // @13
                if (1LL * nums[mid] - nums[first] == mid - first) { // @14
                    lo = mid + 1; // @15
                }
                else { // @17
                    hi = mid; // @18
                }
            }
            int last = lo - 1; // @21
            string label = to_string(nums[first]); // @22
            if (first < last) { // @23
                label += "->" + to_string(nums[last]); // @24
            }
            out.push_back(label); // @26
            first = last + 1; // @27
        }
        return out; // @29
    }
};
%%
auto a=in.ints();
in.check(int(a.size()) <= 48,"数组长度过大。");
for(int i=1;i<int(a.size());i++)in.check(a[i-1]<a[i],"需要严格升序。");
return s.summaryRanges(a);
