class Solution {
public:
    vector<double> randPoint(int radius, int cx, int cy, int seed) { // @5
        long long state = seed; // @6
        state = state * 48271 % 2147483647; // @7
        double u = state / 2147483647.0; // @8
        state = state * 48271 % 2147483647; // @9
        double v = state / 2147483647.0; // @10
        double rho = radius * sqrt(u); // @11
        double angle = 2 * numbers::pi * v; // @12
        double dx = rho * cos(angle); // @13
        double dy = rho * sin(angle); // @14
        int x = cx * 1000000 + int(dx * 1000000); // @15
        int y = cy * 1000000 + int(dy * 1000000); // @16
        return {x / 1000000.0, y / 1000000.0}; // @17
    }
};
%%
int r=in.range(in.num(),1,100), x=in.range(in.num(),-100,100);
int y=in.range(in.num(),-100,100), seed=in.range(in.num(),1,2147483646);
return s.randPoint(r,x,y,seed);
