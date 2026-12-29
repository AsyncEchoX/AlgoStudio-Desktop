class Solution {
public:
    vector<string> newUsers(vector<int>& ids, vector<int>& types, vector<string>& dates) { // @5
        int n = int(ids.size()); // @6
        unordered_map<string,int> totals; // @7
        unordered_map<int,string> first; // @8
        for (int i = 0; i < n; ++i) { // @9
            if (types[i] == 0) { // @10
                int user = ids[i]; // @11
                if (!first.count(user) || dates[i] < first.at(user)) { // @12
                    first[user] = dates[i]; // @13
                }
            }
        }
        vector<int> users; for (auto& e:first) users.push_back(e.first); // @17
        sort(users.begin(),users.end()); // @18
        for (int user : users) { // @19
            string day = first.at(user); // @20
            if (day >= "2019-04-01" && day <= "2019-06-30") { // @21
                totals[day] += 1; // @22
            }
        }
        vector<string> keys; for (auto& e:totals) keys.push_back(e.first); // @25
        sort(keys.begin(),keys.end()); // @26
        vector<string> out; // @27
        for (const auto& day : keys) { // @28
            string row = day + " " + to_string(totals.at(day)); // @29
            out.push_back(row); // @30
        }
        return out; // @32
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
