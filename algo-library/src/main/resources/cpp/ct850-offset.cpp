class Solution {
public:
    string dayOfTheWeek(int day, int month, int year) { // @5
        int m = month - 1; // @6
        vector<string> names = {"Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"}; // @7
        int days = day - 1; // @8
        for (int y = 1971; y < year; ++y) { // @9
            days += 365; // @10
            if (y % 400 == 0 || (y % 4 == 0 && y % 100 != 0)) { // @11
                days += 1; // @12
            }
        }
        vector<int> length = {31,28,31,30,31,30,31,31,30,31,30,31}; // @15
        if (year % 400 == 0 || (year % 4 == 0 && year % 100 != 0)) { // @16
            length[1] = 29; // @17
        }
        for (int i = 0; i < m; ++i) { // @19
            days += length[i]; // @20
        }
        int idx = (days + 5) % 7; // @22
        return names[idx]; // @23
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
