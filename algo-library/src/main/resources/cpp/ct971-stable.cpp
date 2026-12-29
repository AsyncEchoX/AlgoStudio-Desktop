class Solution {
public:
    vector<string> reorderLogFiles(vector<string>& logs) { // @5
        int n = logs.size(); // @6
        vector<string> key(n); // @7
        vector<int> order(n); // @8
        for (int i=0;i<n;i++) { // @9
            const auto& line = logs[i]; // @10
            int p = line.find(' '); // @11
            if (line[p+1]<'a') { // @12
                key[i] = "{"; // @13
            } else { // @14
                key[i] = line.substr(p+1)+char(1)+line.substr(0,p); // @15
            }
            order[i] = i; // @17
        }
        stable_sort(order.begin(),order.end(),[&](int i,int j){return key[i]<key[j];}); // @19
        vector<string> out(n); // @20
        for (int i=0;i<n;i++) { // @21
            out[i] = logs[order[i]]; // @22
        }
        return out; // @24
    }
};
%%
string raw=in.line();
vector<string> a;
regex rule("[a-z0-9]+( [a-z]+( [a-z]+)*| [0-9]+( [0-9]+)*)");
size_t start=0;
for(size_t i=0;i<=raw.size();i++){
    if(i==raw.size() || raw[i]==';'){
        auto x=raw.substr(start,i-start);
        in.check(x.size()<=64 && regex_match(x,rule),"日志须含标识和同类正文，使用单个空格。");
        a.push_back(x);
        start=i+1;
    }
}
in.check(a.size()<=15,"课堂至多 15 条日志。");
return s.reorderLogFiles(a);
