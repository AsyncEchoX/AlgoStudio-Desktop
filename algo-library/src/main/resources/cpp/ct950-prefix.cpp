class Solution {
public:
    vector<int> xorQueries(const vector<int>& a,const vector<vector<int>>& q) { // @5
        vector<int> out(q.size()); // @6
        vector<int> prefix(a.size()+1); // @7
        for (int i=0;i<int(a.size());i++) { // @8
            prefix[i+1] = prefix[i]^a[i]; // @9
        }
        for (int i=0;i<int(q.size());i++) { // @11
            int l = q[i][0], r = q[i][1]; // @12
            out[i] = prefix[r+1]^prefix[l]; // @13
        }
        return out; // @15
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,1,1000000000);
auto q=in.grid();
in.check(q.size()>=1 && q.size()<=20,"查询数量为 1 至 20。");
for(const auto& e:q) in.check(e.size()==2 && e[0]>=0 && e[0]<=e[1] && e[1]<int(a.size()),"区间必须有效且非空。");
return s.xorQueries(a,q);
