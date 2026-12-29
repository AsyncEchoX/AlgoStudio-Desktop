class Solution {
public:
    int rectangleArea(vector<vector<int>>& rects) { // @5
        int n = int(rects.size()); // @6
        int mod = 1000000007; // @7
        long long area = 0; // @8
        vector<int> xs(2 * n); // @9
        for (int i = 0; i < n; ++i) { // @10
            xs[2 * i] = rects[i][0]; // @11
            xs[2 * i + 1] = rects[i][2]; // @12
        }
        sort(xs.begin(),xs.end()); // @14
        stable_sort(rects.begin(),rects.end(),[](auto const& a,auto const& b){return a[1]<b[1];}); // @15
        for (int i = 1; i < 2 * n; ++i) { // @16
            int width = xs[i] - xs[i - 1]; // @17
            if (width > 0) { // @18
                int top = 0; // @19
                int height = 0; // @20
                for (const auto& r : rects) { // @21
                    if (r[0] <= xs[i - 1] && r[2] >= xs[i]) { // @22
                        height += max(0, r[3] - max(top, r[1])); // @23
                        top = max(top, r[3]); // @24
                    }
                }
                area = (area + 1LL * width * height) % mod; // @27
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
