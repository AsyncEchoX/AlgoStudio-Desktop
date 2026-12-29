class Solution {
public:
    double angleClock(int hour,int minutes) { // @5
        int ticks = (hour%12)*60; // @6
        for (int i=0;i<minutes;i++) { // @7
            ticks = (ticks+720-11)%720; // @8
        }
        int shorter = min(ticks,720-ticks); // @10
        return shorter/2.0; // @11
    }
};
%%
int h=in.range(in.num(),1,12);
int m=in.range(in.num(),0,59);
return s.angleClock(h,m);
