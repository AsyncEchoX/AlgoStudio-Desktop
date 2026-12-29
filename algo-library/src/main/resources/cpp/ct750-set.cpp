class Solution {
public:
    int distributeCandies(const vector<int>& a) { // @5
        int limit = int(a.size())/2; // @6
        unordered_set<int> seen; // @7
        for (int x : a) { // @8
            seen.insert(x); // @9
        }
        int kinds = int(seen.size()); // @11
        return min(kinds,limit); // @12
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=40 && int(a.size())%2==0,"数量应为 2 至 40 项且为偶数。");
for(int x:a) in.range(x,-100000,100000);
return s.distributeCandies(a);
