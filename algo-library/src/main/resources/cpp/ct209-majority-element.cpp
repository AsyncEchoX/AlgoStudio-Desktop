class Solution {
public:
    int majorityElement(const vector<int>& nums) { // @5
        int candidate = 0, votes = 0; // @6
        for (int i = 0; i < int(nums.size()); ++i) { // @7
            int x = nums[i]; // @8
            if (votes == 0) { // @9
                candidate = x; // @10
            }
            votes += x == candidate ? 1 : -1; // @12
        }
        return candidate; // @14
    }
};
%%
auto a = in.ints();
unordered_map<int, int> freq;
bool valid = false;
for (int x : a) if (++freq[x] > int(a.size()) / 2) valid = true;
in.check(valid, "输入中必须有一个数字出现次数严格超过一半");
return s.majorityElement(a);
