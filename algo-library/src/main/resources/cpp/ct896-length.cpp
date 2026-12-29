class Solution {
public:
    int numberOfDays(int year, int month) { // @5
        int idx = month - 1; // @6
        vector<int> days = {31,28,31,30,31,30,31,31,30,31,30,31}; // @7
        bool leap = year % 400 == 0 || (year % 4 == 0 && year % 100 != 0); // @8
        if (month == 2 && leap) { // @9
            return 29; // @10
        }
        return days[idx]; // @12
    }
};
%%
int year=in.range(in.num(),1583,9999);
int month=in.range(in.num(),1,12);
return s.numberOfDays(year,month);
