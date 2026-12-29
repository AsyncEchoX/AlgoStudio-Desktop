class Solution {
public:
    int dayOfYear(const string& date) { // @5
        int y = stoi(date.substr(0, 4)); // @6
        int m = stoi(date.substr(5, 2)); // @7
        int days = stoi(date.substr(8)); // @8
        bool leap = y % 400 == 0 || (y % 4 == 0 && y % 100 != 0); // @9
        vector<int> lengths = {31, leap ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31}; // @10
        for (int i = 0; i < m - 1; ++i) { // @11
            days += lengths[i]; // @12
        }
        return days; // @14
    }
};
%%
auto a = in.line();
for (const auto& date : {a}) {
    in.check(date.size() == 10 && date[4] == '-' && date[7] == '-', "日期格式应为 YYYY-MM-DD。");
    for(int i = 0; i < 10; ++i) if(i != 4 && i != 7) in.check(date[i]>='0' && date[i]<='9',"请输入数字。");
    int y = stoi(date.substr(0,4)), m = stoi(date.substr(5,2)), day = stoi(date.substr(8,2));
    in.range(y,1971,2100);
    in.range(m,1,12);
    int lengths[] = {31,28,31,30,31,30,31,31,30,31,30,31};
    if (y%400==0 || (y%4==0 && y%100!=0)) lengths[1]++;
    in.range(day,1,lengths[m-1]);
}
return s.dayOfYear(a);
