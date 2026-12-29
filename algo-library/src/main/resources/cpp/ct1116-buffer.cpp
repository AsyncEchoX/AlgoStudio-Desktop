class Solution {
public:
    bool backspaceCompare(const string& a,const string& b) { // @5
        string left=edit(a); // @6
        string right=edit(b); // @7
        return left==right; // @8
    }
    string edit(const string& s) { // @10
        string buf; // @11
        for (char ch:s) { // @12
            if (ch!='#') { // @13
                buf.push_back(ch); // @14
            } else if (!buf.empty()) { // @15
                buf.pop_back(); // @16
            }
        }
        return buf; // @19
    }
};
%%
auto a=in.line(); in.check(regex_match(a,regex("[a-z#]{1,40}")),"请输入 1 至 40 个字符，字符集为 a-z#。");
auto b=in.line(); in.check(regex_match(b,regex("[a-z#]{1,40}")),"请输入 1 至 40 个字符，字符集为 a-z#。");
return s.backspaceCompare(a,b);
