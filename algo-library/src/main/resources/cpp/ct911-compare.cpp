class Solution {
public:
    vector<bool> kidsWithCandies(const vector<int>& a,int extra) { // @5
        vector<bool> out; // @6
        for (int x:a) { // @7
            int goal = x+extra; // @8
            bool ok = true; // @9
            for (int other:a) { // @10
                if (other>goal) { // @11
                    ok = false; // @12
                    break; // @13
                }
            }
            out.push_back(ok); // @16
        }
        return out; // @18
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=24,"数量应为 2 至 24 项。");
for(int x:a) in.range(x,1,100);
return s.kidsWithCandies(a,in.range(in.num(),1,50));
