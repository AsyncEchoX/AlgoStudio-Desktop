class Solution {
public:
    bool canReorderDoubled(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> absolute(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            absolute[i] = abs(nums[i]); // @9
        }
        vector<int> order(n); // @11
        for (int i = 0; i < n; ++i) { // @12
            order[i] = i; // @13
        }
        stable_sort(order.begin(), order.end(), [&](int i, int j) { return absolute[i] < absolute[j]; }); // @15
        unordered_map<int,int> freq; // @16
        for (int x : nums) { // @17
            freq[x] += 1; // @18
        }
        for (int i : order) { // @20
            int x = nums[i]; // @21
            if (freq[x] > 0) { // @22
                freq[x] -= 1; // @23
                int y = 2 * x; // @24
                if (!freq.count(y) || freq[y] == 0) { // @25
                    return false; // @26
                }
                freq[y] -= 1; // @28
            }
        }
        return true; // @31
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=40,"数据尺寸无效。");
for(int x:a) in.range(x,-100000,100000);
in.check(int(a.size()) % 2 == 0,"需要偶数个数。");
return s.canReorderDoubled(a);
