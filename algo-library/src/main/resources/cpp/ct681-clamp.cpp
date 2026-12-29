class Solution {
public:
    bool checkOverlap(int radius, int cx, int cy, int x1, int y1, int x2, int y2) { // @5
        int square = radius * radius; // @6
        int x = min(x2, max(x1, cx)); // @7
        int y = min(y2, max(y1, cy)); // @8
        int dx = x - cx; // @9
        int dy = y - cy; // @10
        return dx * dx + dy * dy <= square; // @11
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=7 && int(a.size())<=7,"数据尺寸无效。");
for(int x:a) in.range(x,-10000,10000);
in.check(a[0] >= 1 && a[0] <= 2000 && a[3] < a[5] && a[4] < a[6],"半径或顶点无效。");
return s.checkOverlap(a[0],a[1],a[2],a[3],a[4],a[5],a[6]);
