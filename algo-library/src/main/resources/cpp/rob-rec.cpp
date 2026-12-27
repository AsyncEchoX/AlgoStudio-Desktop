class Solution {
public:
    int rob(const vector<int>& nums) { // @5
        int answer = dfs(nums, int(nums.size())); // @6
        return answer; // @7
    }
private:
    int dfs(const vector<int>& nums, int i) { // @10
        if (i == 0) { // @11
            return 0; // @12
        }
        if (i == 1) { // @14
            return nums[0]; // @15
        }
        int take = dfs(nums, i - 2) + nums[i - 1]; // @17
        int skip = dfs(nums, i - 1); // @18
        int best = max(take, skip); // @19
        return best; // @20
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 12, "请输入 0～12 个整数");
for (int x : a) in.range(x, 0, 10000000);
return s.rob(a);
