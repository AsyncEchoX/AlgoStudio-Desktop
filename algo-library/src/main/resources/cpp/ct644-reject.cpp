class Solution {
public:
    vector<double> randPoint(int radius, int cx, int cy, int seed) { // @5
        long long state = seed; // @6
        vector<double> point; // @7
        while (point.empty()) { // @8
            state = state * 48271 % 2147483647; // @9
            double u = state / 2147483647.0; // @10
            state = state * 48271 % 2147483647; // @11
            double v = state / 2147483647.0; // @12
            double dx = radius * (2 * u - 1); // @13
            double dy = radius * (2 * v - 1); // @14
            if (dx * dx + dy * dy <= radius * radius) { // @15
                int x = cx * 1000000 + int(dx * 1000000); // @16
                int y = cy * 1000000 + int(dy * 1000000); // @17
                point = {x / 1000000.0, y / 1000000.0}; // @18
            }
        }
        return point; // @21
    }
};
%%
int r=in.range(in.num(),1,100), x=in.range(in.num(),-100,100);
int y=in.range(in.num(),-100,100), seed=in.range(in.num(),1,2147483646);
return s.randPoint(r,x,y,seed);
