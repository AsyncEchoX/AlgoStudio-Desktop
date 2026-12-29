class Solution {
public:
    vector<int> risingTemperature(vector<int>& ids, vector<string>& dates, vector<int>& temps) { // @5
        int n = int(ids.size()); // @6
        vector<int> days(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            string d = dates[i]; // @9
            days[i] = int(chrono::sys_days(chrono::year(stoi(d.substr(0,4))) / stoi(d.substr(5,2)) / stoi(d.substr(8))).time_since_epoch().count()); // @10
        }
        vector<int> out; // @12
        unordered_map<int,int> weather; // @13
        for (int i = 0; i < n; ++i) { // @14
            weather[days[i]] = temps[i]; // @15
        }
        for (int i = 0; i < n; ++i) { // @17
            int prev = days[i] - 1; // @18
            if (weather.count(prev) > 0) { // @19
                int old = weather.at(prev); // @20
                if (temps[i] > old) { // @21
                    out.push_back(ids[i]); // @22
                }
            }
        }
        sort(out.begin(), out.end()); // @26
        return out; // @27
    }
};
%%
auto ids=in.ints();auto dates=in.words();auto temps=in.ints();
in.check(int(ids.size()) <= 32 && int(ids.size()) == int(dates.size()) && int(ids.size()) == int(temps.size()),"列长不一致或超出限制。");
in.check(set<int>(ids.begin(),ids.end()).size()==ids.size() && set<string>(dates.begin(),dates.end()).size()==dates.size(),"编号和日期需要分别唯一。");
for(auto& x:dates){in.check(regex_match(x,regex("[0-9]{4}-[0-9]{2}-[0-9]{2}")),"日期格式无效。");
int y=in.range(stoi(x.substr(0,4)),1,9999),m=in.range(stoi(x.substr(5,2)),1,12);

int days[]={31,28,31,30,31,30,31,31,30,31,30,31};
if(y%400==0 || (y%4==0 && y%100!=0))days[1]++;
in.range(stoi(x.substr(8)),1,days[m-1]);}
return s.risingTemperature(ids,dates,temps);
