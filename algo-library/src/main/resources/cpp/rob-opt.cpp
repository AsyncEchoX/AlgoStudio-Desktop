class Solution {
public:
    int rob(const vector<int>& nums) { // @5
        int a = 0, b = 0; // @6
        for (int i = 0; i < int(nums.size()); ++i) { // @7
            int next = max(b, a + nums[i]); // @8
            a = b; // @9
            b = next; // @10
        }
        return b; // @12
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 80, "请输入 0～80 个整数");
for (int x : a) in.range(x, 0, 10000000);
return s.rob(a);
