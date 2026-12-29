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
        vector<int> used(n); // @16
        for (int step = 0; step < n; ++step) { // @17
            int pos = n - 1 - step; // @18
            int i = order[pos]; // @19
            if (used[i] == 0) { // @20
                int x = nums[i]; // @21
                if (x % 2 != 0) { // @22
                    return false; // @23
                }
                int mate = -1; // @25
                for (int j = 0; j < pos; ++j) { // @26
                    int v = order[j]; // @27
                    if (used[v] == 0 && nums[v] == x / 2) { // @28
                        mate = v; // @29
                        break; // @30
                    }
                }
                if (mate < 0) { // @33
                    return false; // @34
                }
                used[i] = 1; // @36
                used[mate] = 1; // @37
            }
        }
        return true; // @40
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=40,"数据尺寸无效。");
for(int x:a) in.range(x,-100000,100000);
in.check(int(a.size()) % 2 == 0,"需要偶数个数。");
return s.canReorderDoubled(a);
