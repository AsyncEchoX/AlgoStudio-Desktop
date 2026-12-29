class Solution {
public:
    double angleClock(int hour,int minutes) { // @5
        double h = (hour%12)*30+minutes*0.5; // @6
        int m = minutes*6; // @7
        double gap = abs(h-m); // @8
        double answer = min(gap,360-gap); // @9
        return answer; // @10
    }
};
%%
int h=in.range(in.num(),1,12);
int m=in.range(in.num(),0,59);
return s.angleClock(h,m);
