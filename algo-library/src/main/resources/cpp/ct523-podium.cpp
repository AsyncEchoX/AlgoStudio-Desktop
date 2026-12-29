class Solution {
public:
    int thirdMax(vector<int>& nums) { // @5
        long long low = -2147483649LL; // @6
        long long first = low, second = low, third = low; // @7
        for (int i = 0; i < int(nums.size()); ++i) { // @8
            int x = nums[i]; // @9
            bool duplicate = x == first || x == second || x == third; // @10
            if (duplicate) { // @11
                continue; // @12
            }
            if (x > first) { // @14
                third = second; // @15
                second = first; // @16
                first = x; // @17
            } else if (x > second) { // @18
                third = second; // @19
                second = x; // @20
            } else if (x > third) { // @21
                third = x; // @22
            }
        }
        return int(third == low ? first : third); // @25
    }
};
%%
auto a = in.ints();
in.range(int(a.size()), 1, 80);
return s.thirdMax(a);
