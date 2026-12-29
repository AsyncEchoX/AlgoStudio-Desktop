class Solution {
public:
    bool circularArrayLoop(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> next(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            int j = (i + nums[i] % n + n) % n; // @9
            next[i] = -1; // @10
            if (j != i && (nums[i] > 0) == (nums[j] > 0)) { // @11
                next[i] = j; // @12
            }
        }
        vector<int> mark(n); // @15
        for (int start = 0; start < n; ++start) { // @16
            int tag = start + 1; // @17
            int u = start; // @18
            while (u >= 0 && mark[u] == 0) { // @19
                mark[u] = tag; // @20
                u = next[u]; // @21
            }
            if (u >= 0 && mark[u] == tag) { // @23
                return true; // @24
            }
        }
        return false; // @27
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=36,"数据尺寸无效。");
for(int x:a) in.range(x,-2147483648,2147483647);
for(int x:a)in.check(x!=0,"步数必须非零。");
return s.circularArrayLoop(a);
