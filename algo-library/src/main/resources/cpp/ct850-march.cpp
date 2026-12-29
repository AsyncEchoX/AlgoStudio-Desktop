class Solution {
public:
    string dayOfTheWeek(int day, int month, int year) { // @5
        int m = month - 1; // @6
        vector<string> names = {"Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"}; // @7
        int y = year; // @8
        if (month < 3) { // @9
            y -= 1; // @10
        }
        vector<int> offset = {0,3,2,5,0,3,5,1,4,6,2,4}; // @12
        int leaps = y / 4 - y / 100 + y / 400; // @13
        int idx = (y + leaps + offset[m] + day) % 7; // @14
        return names[idx]; // @15
    }
};
%%
int day=in.range(in.num(),1,31);
int month=in.range(in.num(),1,12);
int year=in.range(in.num(),1971,2100);
int md[]={31,28,31,30,31,30,31,31,30,31,30,31};
if(year%400==0 || (year%4==0 && year%100!=0))md[1]++;
in.check(day<=md[month-1],"日期无效。");
return s.dayOfTheWeek(day,month,year);
