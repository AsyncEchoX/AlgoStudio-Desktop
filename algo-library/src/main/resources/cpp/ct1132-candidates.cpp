class Solution {
public:
    vector<string> movieRating(const vector<string>& titles,const vector<string>& users,const vector<vector<int>>& data) { // @5
        int m=titles.size(); // @6
        int n=users.size(); // @7
        int who=0; // @8
        int best=-1; // @9
        for (int i=0;i<n;i++) { // @10
            int hits=0; // @11
            for (const auto& row:data) { // @12
                if (row[1]==i+1) { // @13
                    hits++; // @14
                }
            }
            if (hits>best || (hits==best && users[i]<users[who])) { // @17
                who=i; // @18
                best=hits; // @19
            }
        }
        int film=0; // @22
        int rank=-1; // @23
        for (int i=0;i<m;i++) { // @24
            int hits=0; // @25
            int sum=0; // @26
            for (const auto& row:data) { // @27
                if (row[0]==i+1 && row[3]>=20200201 && row[3]<=20200229) { // @28
                    hits++; // @29
                    sum+=row[2]; // @30
                }
            }
            if (hits>0) { // @33
                int score=1600*sum/hits; // @34
                if (score>rank || (score==rank && titles[i]<titles[film])) { // @35
                    film=i; // @36
                    rank=score; // @37
                }
            }
        }
        return {users[who],titles[film]}; // @41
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
