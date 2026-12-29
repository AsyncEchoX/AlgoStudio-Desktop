class Solution {
public:
    int singleNumber(vector<int>& nums) { // @5
        unordered_set<int> odd = unordered_set<int>(); // @6
        for (int num : nums) { // @7
            if (odd.contains(num)) { // @8
                odd.erase(num); // @9
            } else { // @10
                odd.insert(num); // @11
            }
        }
        for (int num : nums) { // @14
            if (odd.contains(num)) { // @15
                return num; // @16
            }
        }
        return 0; // @19
    }
};
%%
auto nums = in.ints();
in.check(int(nums.size()) > 0, "至少输入一个数。"s);
return s.singleNumber(nums);
