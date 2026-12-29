class Solution {
public:
    vector<int> pickMany(vector<int>& nums, vector<int>& targets, vector<int>& draws) { // @5
        int n = int(nums.size()); // @6
        int q = int(targets.size()); // @7
        vector<int> answer(q); // @8
        for (int j = 0; j < q; ++j) { // @9
            int remain = draws[j]; // @10
            for (int i = 0; i < n; ++i) { // @11
                if (nums[i] == targets[j]) { // @12
                    if (remain == 0) { // @13
                        answer[j] = i; // @14
                        break; // @15
                    }
                    --remain; // @17
                }
            }
        }
        return answer; // @21
    }
};
%%
auto a = in.ints();
auto targets = in.ints();
auto draws = in.ints();
in.range(int(a.size()), 1, 32);
in.range(int(targets.size()), 1, 16);
in.check(targets.size() == draws.size(), "每个查询都需要一个签号。");
for (int i = 0; i < int(targets.size()); ++i) {
    int m = int(count(a.begin(), a.end(), targets[i]));
    in.check(0 <= draws[i] && draws[i] < m, "目标值不存在或签号越界。");
}
return s.pickMany(a, targets, draws);
