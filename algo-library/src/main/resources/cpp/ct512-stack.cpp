class Solution {
public:
    int carFleet(int target, vector<int>& position, vector<int>& speed) { // @5
        int n = int(position.size()); // @6
        vector<vector<int>> cars(n, vector<int>(2)); // @7
        for (int i = 0; i < n; ++i) { // @8
            cars[i][0] = position[i]; // @9
            cars[i][1] = speed[i]; // @10
        }
        sort(cars.begin(), cars.end()); // @12
        vector<int> stack; // @13
        for (int i = 0; i < n; ++i) { // @14
            while (!stack.empty()) { // @15
                int back = stack.back(); // @16
                long long a = 1LL * (target - cars[back][0]) * cars[i][1]; // @17
                long long b = 1LL * (target - cars[i][0]) * cars[back][1]; // @18
                if (a > b) { // @19
                    break; // @20
                }
                stack.pop_back(); // @22
            }
            stack.push_back(i); // @24
        }
        return int(stack.size()); // @26
    }
};
%%
int target = in.range(in.num(), 1, 1000000);
auto position = in.ints();
auto speed = in.ints();
in.range(int(position.size()), 1, 32);
in.check(speed.size() == position.size(), "位置和速度必须一一对应。");
set<int> seen;
for (int x : position) in.check(seen.insert(in.range(x, 0, target - 1)).second, "起点不能重复。");
for (int v : speed) in.range(v, 1, 1000000);
return s.carFleet(target, position, speed);
