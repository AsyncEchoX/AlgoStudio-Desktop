class Solution {
public:
    vector<int> asteroidCollision(vector<int>& asteroids) { // @5
        vector<int> stack = vector<int>(); // @6
        for (int x : asteroids) { // @7
            bool alive = true; // @8
            while (x < 0 && int(stack.size()) > 0 && stack.back() > 0) { // @9
                int top = stack.back(); // @10
                if (top <= -x) { // @11
                    stack.pop_back(); // @12
                }
                if (top >= -x) { // @14
                    alive = false; // @15
                    break; // @16
                }
            }
            if (alive) { // @19
                stack.push_back(x); // @20
            }
        }
        return stack; // @23
    }
};
%%
auto asteroids = in.ints();
in.check(0 <= int(asteroids.size()) && int(asteroids.size()) <= 56, "asteroids 长度应在 0 到 56 之间。"s);
for (int item : asteroids) {
    in.check(-10000 <= item && item <= 10000, "asteroids 每个值应在 -10000 至 10000 之间。"s);
}
for (int xIn : asteroids) {
    in.check(xIn != 0, "小行星不能为零。"s);
}
return s.asteroidCollision(asteroids);
