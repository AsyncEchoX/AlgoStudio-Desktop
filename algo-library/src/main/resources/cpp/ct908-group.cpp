class Solution {
public:
    vector<string> groupProducts(vector<string>& dates, vector<string>& products) { // @5
        int n = int(dates.size()); // @6
        vector<string> out; // @7
        map<string, set<string>> groups; // @8
        for (int i = 0; i < n; ++i) { // @9
            groups[dates[i]].insert(products[i]); // @10
        }
        for (const auto& [day, items] : groups) { // @12
            int count = 0; // @13
            string text; // @14
            for (const auto& name : items) { // @15
                text += (count == 0 ? "" : ",") + name; // @16
                count += 1; // @17
            }
            string row = day + " " + to_string(count) + " " + text; // @19
            out.push_back(row); // @20
        }
        return out; // @22
    }
};
%%
auto dates=in.words(), names=in.words();
in.check(int(dates.size()) <= 32 && int(dates.size()) == int(names.size()),"两列记录长度无效。");
for(auto& x:names)in.check(regex_match(x,regex("[a-zA-Z-]{1,24}")) && x.find_first_not_of('-')!=string::npos,"产品名无效。");
for(auto& x:dates){in.check(regex_match(x,regex("[0-9]{4}-[0-9]{2}-[0-9]{2}")),"日期格式无效。");
int y=in.range(stoi(x.substr(0,4)),1,9999),m=in.range(stoi(x.substr(5,2)),1,12);

int days[]={31,28,31,30,31,30,31,31,30,31,30,31};
if(y%400==0 || (y%4==0 && y%100!=0))days[1]++;
in.range(stoi(x.substr(8)),1,days[m-1]);}
return s.groupProducts(dates,names);
