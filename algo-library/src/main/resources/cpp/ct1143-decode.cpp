class Solution {
public:
    bool isOneBitCharacter(const vector<int>& bits) { // @5
        int n=bits.size(); // @6
        int i=0; // @7
        while (i<n-1) { // @8
            int step=1+bits[i]; // @9
            i+=step; // @10
        }
        return i==n-1; // @12
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=60,"数量应为 1 至 60 项。");
for(int x:a) in.range(x,0,1);
in.check(a.back()==0,"末位必须为零。"); return s.isOneBitCharacter(a);
