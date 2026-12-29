class Solution {
public:
    int visiblePoints(vector<vector<int>>& points, int angle, vector<int>& location) { // @5
        int n = int(points.size()); // @6
        double circle = 2 * acos(-1.0); // @7
        double limit = angle * circle / 360.0 + 1e-12; // @8
        int same = 0; // @9
        int best = 0; // @10
        vector<double> dirs; // @11
        for (int i = 0; i < n; ++i) { // @12
            int ax = points[i][0] - location[0]; // @13
            int ay = points[i][1] - location[1]; // @14
            if (ax == 0 && ay == 0) { // @15
                same += 1; // @16
            }
            else { // @18
                double theta = atan2(ay, ax); // @19
                dirs.push_back(theta); // @20
            }
        }
        sort(dirs.begin(), dirs.end()); // @23
        int size = n - same; // @24
        for (int i = 0; i < size; ++i) { // @25
            dirs.push_back(dirs[i] + circle); // @26
        }
        int right = 0; // @28
        for (int left = 0; left < size; ++left) { // @29
            while (right < left + size && dirs[right] - dirs[left] <= limit) { // @30
                right += 1; // @31
            }
            best = max(best, right - left); // @33
        }
        return best + same; // @35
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
