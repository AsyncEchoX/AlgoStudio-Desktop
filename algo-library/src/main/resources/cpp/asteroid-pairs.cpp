class Solution {
public:
    vector<int> asteroidCollision(vector<int>& asteroids) { // @5
        vector<int> current = vector<int>(); // @6
        for (int x : asteroids) { // @7
            current.push_back(x); // @8
        }
        int i = 0; // @10
        while (i + 1 < int(current.size())) { // @11
            int a = current[i]; // @12
            int b = current[i + 1]; // @13
            if (a > 0 && b < 0) { // @14
                if (a >= -b) { // @15
                    current.erase(current.begin() + (i + 1)); // @16
                }
                if (a <= -b) { // @18
                    current.erase(current.begin() + i); // @19
                }
                i = std::max(0, i - 1); // @21
            } else { // @22
                i += 1; // @23
            }
        }
        return current; // @26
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
