class Solution {
public:
    int singleNumber(const vector<int>& nums) { // @5
        int acc = 0; // @6
        for (int i = 0; i < int(nums.size()); ++i) { // @7
            int x = nums[i]; // @8
            acc ^= x; // @9
        }
        return acc; // @11
    }
};
%%
auto a = in.ints();
unordered_map<int, int> freq;
for (int x : a) ++freq[x];
int single = 0;
for (auto [x, count] : freq) {
    if (count == 1) ++single;
    in.check(count <= 2, "每个数最多出现两次");
}
in.check(single == 1, "需要恰好一个数出现一次，其余数字各出现两次");
return s.singleNumber(a);
