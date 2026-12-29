class Solution {
public:
    int distributeCandies(const vector<int>& a) { // @5
        int limit = int(a.size())/2; // @6
        auto b = a; // @7
        sort(b.begin(),b.end()); // @8
        int kinds = 0; // @9
        for (int i=0;i<int(b.size());i++) { // @10
            if (i==0 || b[i]!=b[i-1]) { // @11
                kinds++; // @12
                if (kinds == limit) { // @13
                    return kinds; // @14
                }
            }
        }
        return kinds; // @18
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=40 && int(a.size())%2==0,"数量应为 2 至 40 项且为偶数。");
for(int x:a) in.range(x,-100000,100000);
return s.distributeCandies(a);
