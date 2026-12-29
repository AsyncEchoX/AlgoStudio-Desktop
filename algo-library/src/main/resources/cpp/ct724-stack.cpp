class Solution {
public:
    int lengthLongestPath(const string& input) { // @5
        int best = 0; // @6
        istringstream source(input); // 准备按行读取。
        string entry; // 暂存一个条目。
        vector<int> stack; // @7
        int sum = 0; // @8
        while (getline(source,entry)) { // @9
            int d = 0; // @10
            while (entry[d]==9) { // @11
                d++; // @12
            }
            string name = entry.substr(d); // @14
            while (int(stack.size())>d) { // @15
                sum -= stack.back(); // @16
                stack.pop_back(); // 弹出旧段。
            }
            stack.push_back(int(name.size())); // @18
            sum += int(name.size()); // @19
            int length = sum+d; // @20
            if (name.find('.')!=string::npos) { // @21
                best = max(best,length); // @22
            }
        }
        return best; // @25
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
