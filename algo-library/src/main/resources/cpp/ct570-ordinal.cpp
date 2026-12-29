class Solution {
public:
    int daysBetweenDates(const string& a, const string& b) { // @5
        int delta = 0; // @6
        for (int idx = 0; idx < 2; ++idx) { // @7
            string date = idx == 0 ? a : b; // @8
            int y = stoi(date.substr(0, 4)); // @9
            int m = stoi(date.substr(5, 2)); // @10
            int days = stoi(date.substr(8)); // @11
            bool leap = y % 400 == 0 || (y % 4 == 0 && y % 100 != 0); // @12
            vector<int> lengths = {31, leap ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31}; // @13
            for (int i = 0; i < m - 1; ++i) { // @14
                days += lengths[i]; // @15
            }
            int years = y - 1; // @17
            int serial = years * 365 + years / 4 - years / 100 + years / 400 + days; // @18
            delta += idx == 0 ? serial : -serial; // @19
        }
        return abs(delta); // @21
    }
};
%%
auto a = in.line();
auto b = in.line();
for (const auto& date : {a, b}) {
    in.check(date.size() == 10 && date[4] == '-' && date[7] == '-', "日期格式应为 YYYY-MM-DD。");
    for(int i = 0; i < 10; ++i) if(i != 4 && i != 7) in.check(date[i]>='0' && date[i]<='9',"请输入数字。");
    int y = stoi(date.substr(0,4)), m = stoi(date.substr(5,2)), day = stoi(date.substr(8,2));
    in.range(y,1971,2100);
    in.range(m,1,12);
    int lengths[] = {31,28,31,30,31,30,31,31,30,31,30,31};
    if (y%400==0 || (y%4==0 && y%100!=0)) lengths[1]++;
    in.range(day,1,lengths[m-1]);
}
return s.daysBetweenDates(a, b);
