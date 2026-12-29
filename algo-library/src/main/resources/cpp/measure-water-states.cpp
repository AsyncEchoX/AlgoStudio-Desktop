class Solution {
public:
    bool canMeasureWater(int a, int b, int target) { // @5
        deque<vector<int>> queue = deque<vector<int>>(); // @6
        queue.push_back(vector<int>{0, 0}); // @7
        unordered_set<int> seen = unordered_set<int>(); // @8
        seen.insert(0); // @9
        while (int(queue.size()) > 0) { // @10
            vector<int> cur = queue.front(); // @11
            queue.pop_front(); // @12
            int x = cur[0]; // @13
            int y = cur[1]; // @14
            if (x + y == target) { // @15
                return true; // @16
            }
            int toB = std::min(x, b - y); // @18
            int toA = std::min(y, a - x); // @19
            vector<int> first = vector<int>{0, a, x, x, x - toB, x + toA}; // @20
            vector<int> second = vector<int>{y, y, 0, b, y + toB, y - toA}; // @21
            for (int i = 0; i < 6; ++i) { // @22
                int code = first[i] * (b + 1) + second[i]; // @23
                if (!seen.contains(code)) { // @24
                    seen.insert(code); // @25
                    queue.push_back(vector<int>{first[i], second[i]}); // @26
                }
            }
        }
        return false; // @30
    }
};
%%
auto a = in.num();
auto b = in.num();
auto target = in.num();
in.check(1 <= a && a <= 24, "a 取值为 1 至 24。"s);
in.check(1 <= b && b <= 24, "b 取值为 1 至 24。"s);
in.check(0 <= target && target <= 100, "target 取值为 0 至 100。"s);
return s.canMeasureWater(a, b, target);
