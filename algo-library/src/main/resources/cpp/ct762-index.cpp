class Solution {
public:
    vector<int> pancakeSort(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> out; // @7
        vector<int> origin(n + 1); // @8
        for (int i = 0; i < n; ++i) { // @9
            origin[nums[i]] = i; // @10
        }
        for (int size = n; size > 1; --size) { // @12
            int p = origin[size]; // @13
            for (int k : out) { // @14
                if (p < k) { // @15
                    p = k - 1 - p; // @16
                }
            }
            if (p != size - 1) { // @19
                if (p > 0) { // @20
                    out.push_back(p + 1); // @21
                }
                out.push_back(size); // @23
            }
        }
        return out; // @26
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=16,"数据尺寸无效。");
for(int x:a) in.range(x,1,16);
in.check(set<int>(a.begin(),a.end()).size()==a.size() && *max_element(a.begin(),a.end())<=int(a.size()),"需要排列。");
return s.pancakeSort(a);
