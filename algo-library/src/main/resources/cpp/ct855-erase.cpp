class Solution {
public:
    string makeGood(const string& s) { // @5
        string a = s; // @6
        int i = 0; // @7
        while (i+1<int(a.size())) { // @8
            int gap = abs(a[i]-a[i+1]); // @9
            if (gap==32) { // @10
                a.erase(i,2); // @11
                i = max(0,i-1); // @12
            } else { // @13
                i++; // @14
            }
        }
        return a; // @17
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=40 && all_of(a.begin(),a.end(),[](char ch){return (ch>='a' && ch<='z') || (ch>='A' && ch<='Z');}),"请输入长度为 1 至 40 的英文字母串。");
return s.makeGood(a);
