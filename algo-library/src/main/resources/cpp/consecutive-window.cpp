class Solution {
public:
    vector<vector<int>> findContinuousSequence(int target) { // @5
        int left = 1; // @6
        int right = 2; // @7
        int total = 3; // @8
        vector<vector<int>> result = vector<vector<int>>(); // @9
        while (left * 2 < target) { // @10
            if (total < target) { // @11
                right += 1; // @12
                total += right; // @13
            } else { // @14
                if (total == target) { // @15
                    vector<int> row = vector<int>(); // @16
                    for (int i = left; i < right + 1; ++i) { // @17
                        row.push_back(i); // @18
                    }
                    result.push_back(row); // @20
                }
                total -= left; // @22
                left += 1; // @23
            }
        }
        return result; // @26
    }
};
%%
auto target = in.num();
in.check(1 <= target && target <= 1200, "target 取值为 1 至 1200。"s);
return s.findContinuousSequence(target);
