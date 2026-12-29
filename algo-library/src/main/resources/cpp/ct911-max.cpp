class Solution {
public:
    vector<bool> kidsWithCandies(const vector<int>& a,int extra) { // @5
        vector<bool> out; // @6
        int best = a[0]; // @7
        for (int x:a) { // @8
            best = max(best,x); // @9
        }
        for (int x:a) { // @11
            bool ok = x+extra>=best; // @12
            out.push_back(ok); // @13
        }
        return out; // @15
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=24,"数量应为 2 至 24 项。");
for(int x:a) in.range(x,1,100);
return s.kidsWithCandies(a,in.range(in.num(),1,50));
