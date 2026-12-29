class Solution {
public:
    int daysBetweenDates(const string& a, const string& b) { // @5
        auto first = chrono::sys_days(chrono::year(stoi(a.substr(0,4))) / stoi(a.substr(5,2)) / stoi(a.substr(8))); // @6
        auto second = chrono::sys_days(chrono::year(stoi(b.substr(0,4))) / stoi(b.substr(5,2)) / stoi(b.substr(8))); // @7
        int delta = int((second - first).count()); // @8
        return abs(delta); // @9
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
