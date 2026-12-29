class Solution {
public:
    vector<string> movieRating(const vector<string>& titles,const vector<string>& users,const vector<vector<int>>& data) { // @5
        int m=titles.size(); // @6
        int n=users.size(); // @7
        vector<int> freq(n); // @8
        vector<int> total(m); // @9
        vector<int> count(m); // @10
        for (const auto& row:data) { // @11
            int u=row[1]-1; // @12
            freq[u]++; // @13
            if (row[3]/100==202002) { // @14
                int i=row[0]-1; // @15
                total[i]+=row[2]; // @16
                count[i]++; // @17
            }
        }
        int who=0; // @20
        for (int i=1;i<n;i++) { // @21
            if (freq[i]>freq[who] || (freq[i]==freq[who] && users[i]<users[who])) { // @22
                who=i; // @23
            }
        }
        int film=-1; // @26
        for (int i=0;i<m;i++) { // @27
            if (count[i]>0) { // @28
                int diff=film<0?1:total[i]*count[film]-total[film]*count[i]; // @29
                if (diff>0 || (diff==0 && titles[i]<titles[film])) { // @30
                    film=i; // @31
                }
            }
        }
        return {users[who],titles[film]}; // @35
    }
};
%%
auto titles=in.words(); auto users=in.words();
for(const auto& a:{titles,users}){
    in.check(a.size()>0 && a.size()<=24,"电影和用户各 1 至 24 项。");
    set<string> keys;
    for(const string& name:a) in.check(regex_match(name,regex("[A-Za-z]{1,32}")) && keys.insert(name).second,"名称为 1 至 32 个英文字母，各行内唯一。");
}
auto data=in.grid(); in.check(data.size()<=40,"至多四十个评分。");
set<int> seen; bool feb=false;
for(const auto& r:data){
    in.check(r.size()==4,"每条记录应有四个整数。");
    int m=in.range(r[0],1,titles.size()); int u=in.range(r[1],1,users.size());
    in.check(seen.insert(m*100+u).second,"每位用户对同一电影至多评分一次。");
    in.range(r[2],1,5);
    int d=in.range(r[3],10000101,99991231);
    int y=d/10000; int month=in.range(d/100%100,1,12);
    int leap=(y%400==0 || (y%4==0 && y%100!=0))?1:0;
    int days[]={0,31,28+leap,31,30,31,30,31,31,30,31,30,31};
    in.range(d%100,1,days[month]);
    if(d/100==202002) feb=true;
}
in.check(feb,"2020 年二月必须有评分。");
return s.movieRating(titles,users,data);
