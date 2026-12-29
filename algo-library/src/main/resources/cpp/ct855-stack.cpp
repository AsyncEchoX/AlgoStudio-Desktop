class Solution {
public:
    string makeGood(const string& s) { // @5
        string stack; // @6
        for (char c:s) { // @7
            int n = stack.size(); // @8
            if (n>0 && abs(stack.back()-c)==32) { // @9
                stack.pop_back(); // @10
            } else { // @11
                stack.push_back(c); // @12
            }
        }
        return stack; // @15
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=40 && all_of(a.begin(),a.end(),[](char ch){return (ch>='a' && ch<='z') || (ch>='A' && ch<='Z');}),"请输入长度为 1 至 40 的英文字母串。");
return s.makeGood(a);
