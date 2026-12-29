class Solution {
public:
    vector<int> pancakeSort(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> out; // @7
        for (int size = n; size > 1; --size) { // @8
            int p = 0; // @9
            while (nums[p] != size) { // @10
                p += 1; // @11
            }
            if (p != size - 1) { // @13
                if (p > 0) { // @14
                    out.push_back(p + 1); // @15
                    int left = 0; // @16
                    int right = p; // @17
                    while (left < right) { // @18
                        int temp = nums[left]; // @19
                        nums[left] = nums[right]; // @20
                        nums[right] = temp; // @21
                        left += 1; // @22
                        right -= 1; // @23
                    }
                }
                out.push_back(size); // @26
                int left = 0; // @27
                int right = size - 1; // @28
                while (left < right) { // @29
                    int temp = nums[left]; // @30
                    nums[left] = nums[right]; // @31
                    nums[right] = temp; // @32
                    left += 1; // @33
                    right -= 1; // @34
                }
            }
        }
        return out; // @38
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=16,"数据尺寸无效。");
for(int x:a) in.range(x,1,16);
in.check(set<int>(a.begin(),a.end()).size()==a.size() && *max_element(a.begin(),a.end())<=int(a.size()),"需要排列。");
return s.pancakeSort(a);
