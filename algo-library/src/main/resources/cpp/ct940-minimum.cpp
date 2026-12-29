class Solution {
public:
    int minMoves(vector<int>& a) { // @5
        long long total = 0; // @6
        int low = a[0]; // @7
        for (int x:a) { // @8
            low = min(low,x); // @9
        }
        for (int x:a) { // @11
            total += 1LL*x-low; // @12
        }
        return int(total); // @14
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,-1000000,1000000);
return s.minMoves(a);
