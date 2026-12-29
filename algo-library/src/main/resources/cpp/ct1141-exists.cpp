class Solution {
public:
    vector<string> newUsers(vector<int>& ids, vector<int>& types, vector<string>& dates) { // @5
        int n = int(ids.size()); // @6
        unordered_map<string,int> totals; // @7
        for (int i = 0; i < n; ++i) { // @8
            if (types[i] == 0) { // @9
                string day = dates[i]; // @10
                if (day >= "2019-04-01" && day <= "2019-06-30") { // @11
                    bool earlier = false; // @12
                    for (int j = 0; j < n; ++j) { // @13
                        if (types[j] == 0 && ids[j] == ids[i]) { // @14
                            if (dates[j] < day || (dates[j] == day && j < i)) { // @15
                                earlier = true; // @16
                                break; // @17
                            }
                        }
                    }
                    if (!earlier) { // @21
                        totals[day] += 1; // @22
                    }
                }
            }
        }
        vector<string> keys; for (auto& e:totals) keys.push_back(e.first); // @27
        sort(keys.begin(),keys.end()); // @28
        vector<string> out; // @29
        for (const auto& day : keys) { // @30
            string row = day + " " + to_string(totals.at(day)); // @31
            out.push_back(row); // @32
        }
        return out; // @34
    }
};
%%
auto ids=in.ints(),types=in.ints();auto dates=in.words();
in.check(int(ids.size()) <= 36 && int(types.size()) == int(ids.size()) && int(dates.size()) == int(ids.size()),"列长度无效。");
for(int t:types)in.range(t,0,4);
for(auto& x:dates){in.check(regex_match(x,regex("[0-9]{4}-[0-9]{2}-[0-9]{2}")),"日期格式无效。");
int y=in.range(stoi(x.substr(0,4)),1,9999),m=in.range(stoi(x.substr(5,2)),1,12);

int days[]={31,28,31,30,31,30,31,31,30,31,30,31};
if(y%400==0 || (y%4==0 && y%100!=0))days[1]++;
in.range(stoi(x.substr(8)),1,days[m-1]);}
return s.newUsers(ids,types,dates);
