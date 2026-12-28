class Solution {
public:
    int compareVersion(const string& first, const string& second) { // @5
        auto x = split(first); // @6
        auto y = split(second); // @7
        for (int i = 0; i < max(int(x.size()), int(y.size())); i++) { // @8
            string a = clean(i < int(x.size()) ? x[i] : "0"); // @9
            string b = clean(i < int(y.size()) ? y[i] : "0"); // @10
            int cmp = a.size()==b.size() ? a.compare(b) : int(a.size()) - int(b.size()); // @11
            if (cmp != 0) { // @12
                return cmp < 0 ? -1 : 1; // @13
            }
        }
        return 0; // @16
    }
    string clean(const string& s) { // @18
        int k = 0; // @19
        while (k + 1 < int(s.size()) && s[k] == '0') k++; // @20
        return s.substr(k); // @21
    }
    vector<string> split(const string& s) { // 沿点号切分，输入保证各段非空
    istringstream in(s); // 用字符串作为读取来源
    vector<string> out; // 收集拆分出的修订段
    string part; // 本次读入的数字串
    while (getline(in, part, '.')) out.push_back(part); // 逐个保留各段的原始内容
    return out; // 顺序与输入相同
    }
};
%%
auto a=in.line(), b=in.line();
for(const auto& x:{a,b}) in.check(!x.empty() && x.size()<=120 && x.find_first_not_of(".0123456789")==string::npos && x.front()!='.' && x.back()!='.' && x.find("..")==string::npos,"版本号格式不合法");
return s.compareVersion(a,b);
