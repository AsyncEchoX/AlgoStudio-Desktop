class Solution {
public:
    int findString(const vector<string>& a,const string& target) { // @5
        int n = a.size(); // @6
        for (int i=0;i<n;i++) { // @7
            const string& word = a[i]; // @8
            if (word==target) { // @9
                return i; // @10
            }
        }
        return -1; // @13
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
