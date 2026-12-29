class Solution {
public:
    int maxPower(const string& s) { // @5
        int best=1; // @6
        int n=s.size(); // @7
        int left=0; // @8
        while (left<n) { // @9
            int right=left+1; // @10
            while (right<n && s[right]==s[left]) { // @11
                right++; // @12
            }
            best=max(best,right-left); // @14
            left=right; // @15
        }
        return best; // @17
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=50 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 50 的小写字母串。");
return s.maxPower(a);
