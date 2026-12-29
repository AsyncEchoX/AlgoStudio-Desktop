class Solution {
public:
    vector<vector<int>> findContinuousSequence(int target) { // @5
        int length = 1; // @6
        while ((length + 1) * (length + 2) / 2 <= target) { // @7
            length += 1; // @8
        }
        vector<vector<int>> answer = vector<vector<int>>(); // @10
        for (int size = length; size > 1; --size) { // @11
            int rest = target - size * (size - 1) / 2; // @12
            if (rest % size == 0) { // @13
                int first = rest / size; // @14
                vector<int> row = vector<int>(); // @15
                for (int i = 0; i < size; ++i) { // @16
                    row.push_back(first + i); // @17
                }
                answer.push_back(row); // @19
            }
        }
        return answer; // @22
    }
};
%%
auto target = in.num();
in.check(1 <= target && target <= 1200, "target 取值为 1 至 1200。"s);
return s.findContinuousSequence(target);
