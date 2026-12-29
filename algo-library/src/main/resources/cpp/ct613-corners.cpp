class Solution {
public:
    bool isRectangleCover(vector<vector<int>>& rectangles) { // @5
        int n = int(rectangles.size()); // @6
        unordered_set<string> odd; // @7
        int x1 = rectangles[0][0]; // @8
        int y1 = rectangles[0][1]; // @9
        int x2 = rectangles[0][2]; // @10
        int y2 = rectangles[0][3]; // @11
        int area = 0; // @12
        for (int i = 0; i < n; ++i) { // @13
            const auto& a = rectangles[i]; // @14
            x1 = min(x1, a[0]); // @15
            y1 = min(y1, a[1]); // @16
            x2 = max(x2, a[2]); // @17
            y2 = max(y2, a[3]); // @18
            area += (a[2] - a[0]) * (a[3] - a[1]); // @19
            for (int u = 0; u < 4; ++u) { // @20
                if (u % 2 == 0) { // @21
                    for (int v = 1; v <= 3; v += 2) { // @22
                        string key = to_string(a[u]) + "," + to_string(a[v]); // @23
                        if (odd.contains(key)) { // @24
                            odd.erase(key); // @25
                        }
                        else { // @27
                            odd.insert(key); // @28
                        }
                    }
                }
            }
        }
        int bound = (x2 - x1) * (y2 - y1); // @34
        if (odd.size() != 4) { // @35
            return false; // @36
        }
        if (!odd.contains(to_string(x1) + "," + to_string(y1))) { // @38
            return false; // @39
        }
        if (!odd.contains(to_string(x1) + "," + to_string(y2))) { // @41
            return false; // @42
        }
        if (!odd.contains(to_string(x2) + "," + to_string(y1))) { // @44
            return false; // @45
        }
        if (!odd.contains(to_string(x2) + "," + to_string(y2))) { // @47
            return false; // @48
        }
        return area == bound; // @50
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 16 && a[0].size() <= 16, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, -30, 30);
in.check(a[0].size()==4,"需要四个坐标。"); for(auto& r:a) in.check(r[0]<r[2] && r[1]<r[3],"坐标无效。");
return s.isRectangleCover(a);
