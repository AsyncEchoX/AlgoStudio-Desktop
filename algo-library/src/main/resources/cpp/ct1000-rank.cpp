class Solution {
public:
    vector<int> relativeSortArray(vector<int>& a,const vector<int>& b) { // @5
        int n = a.size(); // @6
        int m = b.size(); // @7
        unordered_map<int,int> rank; // @8
        for (int i=0;i<m;i++) { // @9
            rank[b[i]] = i; // @10
        }
        for (int x:a) { // @12
            rank.emplace(x,m+x); // @13
        }
        vector<int> order = a; // @15
        sort(order.begin(),order.end(),[&](int x,int y){return rank.at(x)<rank.at(y);}); // @16
        for (int i=0;i<n;i++) { // @17
            a[i] = order[i]; // @18
        }
        return a; // @20
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,0,1000);
auto b=in.ints();
set<int> keys(a.begin(),a.end());
in.check(!b.empty(),"第二行不能为空。");
for(int y:b)in.check(keys.erase(y)>0,"次序表须由原数组中的互异值组成。");
return s.relativeSortArray(a,b);
