class Solution {
public:
    vector<int> majorityElement(vector<int>& nums) { // @5
        int need = int(nums.size()) / 3 + 1; // @6
        unordered_map<int, int> count; // @7
        vector<int> out; // @8
        for (int i = 0; i < int(nums.size()); ++i) { // @9
            int x = nums[i]; // @10
            int freq = count[x] + 1; // @11
            count[x] = freq; // @12
            if (freq == need) { // @13
                out.push_back(x); // @14
            }
        }
        sort(out.begin(), out.end()); // @17
        return out; // @18
    }
};
%%
auto a = in.ints();
in.check(int(a.size()) > 0, "数组不能为空。");
return s.majorityElement(a);
