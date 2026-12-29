class Solution {
public:
    void duplicateZeros(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int write = n - 1; // @7
        for (int i = 0; i < n; ++i) { // @8
            if (nums[i] == 0) { // @9
                write += 1; // @10
            }
        }
        for (int i = n - 1; i >= 0; --i) { // @13
            int x = nums[i]; // @14
            int copies = x == 0 ? 2 : 1; // @15
            for (int j = 0; j < copies; ++j) { // @16
                if (write < n) { // @17
                    nums[write] = x; // @18
                }
                write -= 1; // @20
            }
        }
        return; // @23
    }
};
%%
auto a=in.ints();
in.check(!a.empty() && a.size()<=32,"数组长度无效。");
for(int x:a) in.range(x,0,9);
s.duplicateZeros(a); return a;
