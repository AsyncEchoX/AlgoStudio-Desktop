class Solution {
public:
    int numIdenticalPairs(const vector<int>& a) { // @5
        int ans = 0; // @6
        vector<int> count(101); // @7
        for (int x:a) { // @8
            int old = count[x]; // @9
            ans += old; // @10
            count[x]++; // @11
        }
        return ans; // @13
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=24,"数量应为 1 至 24 项。");
for(int x:a) in.range(x,1,100);
return s.numIdenticalPairs(a);
