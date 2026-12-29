class Solution {
public:
    vector<bool> canMakePaliQueries(const string& s,const vector<vector<int>>& q) { // @5
        vector<bool> out; // @6
        int n = s.size(); // @7
        vector<int> pref(n+1); // @8
        for (int i=0;i<n;i++) { // @9
            int bit = s[i]-'a'; // @10
            pref[i+1] = pref[i]^(1<<bit); // @11
        }
        for (const auto& query:q) { // @13
            int l = query[0], r = query[1]; // @14
            int mask = pref[r+1]^pref[l]; // @15
            int odd = popcount(unsigned(mask)); // @16
            bool ok = odd/2<=query[2]; // @17
            out.push_back(ok); // @18
        }
        return out; // @20
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=40 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 40 的小写字母串。");
auto q=in.grid();
in.check(q.size()<=20,"至多 20 组查询。");
for(const auto& row:q) in.check(row.size()==3 && row[0]>=0 && row[0]<=row[1] && row[1]<int(a.size()) && row[2]>=0 && row[2]<=int(a.size()),"查询区间或修改次数无效。");
return s.canMakePaliQueries(a,q);
