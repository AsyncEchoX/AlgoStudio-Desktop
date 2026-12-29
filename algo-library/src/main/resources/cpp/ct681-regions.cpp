class Solution {
public:
    bool checkOverlap(int radius, int cx, int cy, int x1, int y1, int x2, int y2) { // @5
        int square = radius * radius; // @6
        bool vertical = x1 <= cx && cx <= x2 && y1 - radius <= cy && cy <= y2 + radius; // @7
        bool horizontal = y1 <= cy && cy <= y2 && x1 - radius <= cx && cx <= x2 + radius; // @8
        if (vertical || horizontal) { // @9
            return true; // @10
        }
        for (int x : {x1,x2}) { // @12
            for (int y : {y1,y2}) { // @13
                int dx = x - cx; // @14
                int dy = y - cy; // @15
                if (dx * dx + dy * dy <= square) { // @16
                    return true; // @17
                }
            }
        }
        return false; // @21
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=7 && int(a.size())<=7,"数据尺寸无效。");
for(int x:a) in.range(x,-10000,10000);
in.check(a[0] >= 1 && a[0] <= 2000 && a[3] < a[5] && a[4] < a[6],"半径或顶点无效。");
return s.checkOverlap(a[0],a[1],a[2],a[3],a[4],a[5],a[6]);
