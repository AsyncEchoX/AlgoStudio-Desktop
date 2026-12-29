class Solution {
public:
    vector<string> groupProducts(vector<string>& dates, vector<string>& products) { // @5
        int n = int(dates.size()); // @6
        vector<string> out; // @7
        vector<int> order(n); // @8
        for (int j = 0; j < n; ++j) { // @9
            order[j] = j; // @10
        }
        sort(order.begin(), order.end(), [&](int a, int b) { return tie(dates[a], products[a]) < tie(dates[b], products[b]); }); // @12
        int i = 0; // @13
        while (i < n) { // @14
            string day = dates[order[i]]; // @15
            string last = ""; // @16
            int count = 0; // @17
            string text; // @18
            while (i < n && dates[order[i]] == day) { // @19
                string name = products[order[i]]; // @20
                if (name != last) { // @21
                    last = name; // @22
                    text += (count == 0 ? "" : ",") + name; // @23
                    count += 1; // @24
                }
                i += 1; // @26
            }
            string row = day + " " + to_string(count) + " " + text; // @28
            out.push_back(row); // @29
        }
        return out; // @31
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
