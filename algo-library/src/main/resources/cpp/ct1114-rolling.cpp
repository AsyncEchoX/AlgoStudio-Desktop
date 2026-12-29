class Solution {
public:
    int maxPower(const string& s) { // @5
        int best=1; // @6
        int n=s.size(); // @7
        int streak=1; // @8
        for (int i=1;i<n;i++) { // @9
            if (s[i]==s[i-1]) { // @10
                streak++; // @11
            } else { // @12
                streak=1; // @13
            }
            best=max(best,streak); // @15
        }
        return best; // @17
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=50 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 50 的小写字母串。");
return s.maxPower(a);
