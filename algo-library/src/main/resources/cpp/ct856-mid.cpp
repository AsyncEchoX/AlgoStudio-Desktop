class Solution {
public:
    int findString(const vector<string>& a,const string& target) { // @5
        int l = 0; // @6
        int r = int(a.size())-1; // @7
        int ans = -1; // @8
        while (l<=r) { // @9
            int m = (l+r)/2; // @10
            int i = m; // @11
            while (i>=l && a[i].empty()) { // @12
                i--; // @13
            }
            if (i<l || a[i]<target) { // @15
                l = m+1; // @16
            } else { // @17
                if (a[i]==target) { // @18
                    ans = i; // @19
                }
                r = i-1; // @21
            }
        }
        return ans; // @24
    }
};
%%
auto a=in.words();
string t=in.line(),prev;
auto valid=[](const string& x){return !x.empty() && x.size()<=16 && all_of(x.begin(),x.end(),[](char v){return v>='a' && v<='z';});};
in.check(a.size()<=40 && valid(t),"至多 40 项，目标为 1 至 16 个小写字母。");
for(auto& x:a){
    if(x=="-") x="";
    else {
        in.check(valid(x) && x>=prev,"非空项须为有序小写单词。");
        prev=x;
    }
}
return s.findString(a,t);
