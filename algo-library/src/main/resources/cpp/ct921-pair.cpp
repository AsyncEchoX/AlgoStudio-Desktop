class Solution {
public:
    vector<bool> canMakePaliQueries(const string& s,const vector<vector<int>>& q) { // @5
        vector<bool> out; // @6
        for (const auto& query:q) { // @7
            int l = query[0], r = query[1]; // @8
            unordered_set<char> free; // @9
            for (int i=l;i<=r;i++) { // @10
                char c = s[i]; // @11
                if (free.count(c)) { // @12
                    free.erase(c); // @13
                } else { // @14
                    free.insert(c); // @15
                }
            }
            int odd = free.size(); // @18
            bool ok = odd/2<=query[2]; // @19
            out.push_back(ok); // @20
        }
        return out; // @22
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=40 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 40 的小写字母串。");
auto q=in.grid();
in.check(q.size()<=20,"至多 20 组查询。");
for(const auto& row:q) in.check(row.size()==3 && row[0]>=0 && row[0]<=row[1] && row[1]<int(a.size()) && row[2]>=0 && row[2]<=int(a.size()),"查询区间或修改次数无效。");
return s.canMakePaliQueries(a,q);
