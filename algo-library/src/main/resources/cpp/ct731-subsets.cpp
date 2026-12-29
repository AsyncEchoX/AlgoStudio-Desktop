class Solution {
public:
    int rectangleArea(vector<vector<int>>& rects) { // @5
        int n = int(rects.size()); // @6
        int mod = 1000000007; // @7
        long long area = 0; // @8
        int limit = 1 << n; // @9
        for (int mask = 1; mask < limit; ++mask) { // @10
            int x1 = 0; // @11
            int y1 = 0; // @12
            int x2 = 1000000000; // @13
            int y2 = 1000000000; // @14
            int count = 0; // @15
            for (int i = 0; i < n; ++i) { // @16
                if ((mask & (1 << i)) != 0) { // @17
                    count += 1; // @18
                    x1 = max(x1, rects[i][0]); // @19
                    y1 = max(y1, rects[i][1]); // @20
                    x2 = min(x2, rects[i][2]); // @21
                    y2 = min(y2, rects[i][3]); // @22
                }
            }
            if (x1 < x2 && y1 < y2) { // @25
                long long term = 1LL * (x2 - x1) * (y2 - y1) % mod; // @26
                area = (area + (count % 2 == 1 ? term : mod - term)) % mod; // @27
            }
        }
        return int(area); // @30
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=8 && (int(a.size())==0 || int(a[0].size())==4),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,1000000000);

for(auto& r:a) in.check(r[0]<r[2] && r[1]<r[3],"矩形无效。");
return s.rectangleArea(a);
