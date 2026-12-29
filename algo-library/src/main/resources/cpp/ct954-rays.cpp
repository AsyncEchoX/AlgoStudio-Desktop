class Solution {
public:
    int visiblePoints(vector<vector<int>>& points, int angle, vector<int>& location) { // @5
        int n = int(points.size()); // @6
        double circle = 2 * acos(-1.0); // @7
        double limit = angle * circle / 360.0 + 1e-12; // @8
        int same = 0; // @9
        int best = 0; // @10
        for (int i = 0; i < n; ++i) { // @11
            int ax = points[i][0] - location[0]; // @12
            int ay = points[i][1] - location[1]; // @13
            if (ax == 0 && ay == 0) { // @14
                same += 1; // @15
            }
            else { // @17
                int count = 0; // @18
                for (int j = 0; j < n; ++j) { // @19
                    int bx = points[j][0] - location[0]; // @20
                    int by = points[j][1] - location[1]; // @21
                    if (bx != 0 || by != 0) { // @22
                        int cross = ax * by - ay * bx; // @23
                        int dot = ax * bx + ay * by; // @24
                        double theta = atan2(cross, dot); // @25
                        if (theta < 0) { // @26
                            theta += circle; // @27
                        }
                        if (theta <= limit) { // @29
                            count += 1; // @30
                        }
                    }
                }
                best = max(best, count); // @34
            }
        }
        return best + same; // @37
    }
};
%%
auto p=in.grid();
in.check(int(p.size())>=1 && int(p.size())<=24 && (int(p.size())==0 || int(p[0].size())==2),"数据尺寸无效。");
for(auto& row:p) for(int x:row) in.range(x,0,100);

int angle=in.range(in.num(),0,359);
auto loc=in.ints();
in.check(int(loc.size())>=2 && int(loc.size())<=2,"数据尺寸无效。");
for(int x:loc) in.range(x,0,100);
return s.visiblePoints(p,angle,loc);
