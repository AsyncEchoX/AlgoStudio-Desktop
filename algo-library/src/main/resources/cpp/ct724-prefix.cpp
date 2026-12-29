class Solution {
public:
    int lengthLongestPath(const string& input) { // @5
        int best = 0; // @6
        istringstream source(input); // 准备按行读取。
        string entry; // 暂存一个条目。
        vector<int> prefix(input.size()+2); // @7
        while (getline(source,entry)) { // @8
            int d = 0; // @9
            while (entry[d]==9) { // @10
                d++; // @11
            }
            string name = entry.substr(d); // @13
            int length = prefix[d]+int(name.size()); // @14
            prefix[d+1] = length+1; // @15
            if (name.find('.')!=string::npos) { // @16
                best = max(best,length); // @17
            }
        }
        return best; // @20
    }
};
%%
auto t=in.line();
in.check(!t.empty() && t.size()<=200 && t.back()!=';',"演示串为 1 至 200 字符。");
istringstream ss(t);
string x;
int limit=0;
while(getline(ss,x,';')){
    int d=0;
    while(d<int(x.size()) && x[d]=='>') ++d;
    string name=x.substr(d);
    in.check(d<=limit && name.find_first_not_of(" ")!=string::npos && name.find_first_not_of("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789. _-")==string::npos,"名称为空、含非法字符或缺少父目录。");
    limit=name.find('.')==string::npos ? d+1 : d;
}
replace(t.begin(),t.end(),';',char(10));
replace(t.begin(),t.end(),'>',char(9));
return s.lengthLongestPath(t);
