class Solution {
public:
    bool isOneBitCharacter(const vector<int>& bits) { // @5
        int n=bits.size(); // @6
        int i=n-2; // @7
        int ones=0; // @8
        while (i>=0 && bits[i]==1) { // @9
            ones++; // @10
            i--; // @11
        }
        return ones%2==0; // @13
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=60,"数量应为 1 至 60 项。");
for(int x:a) in.range(x,0,1);
in.check(a.back()==0,"末位必须为零。"); return s.isOneBitCharacter(a);
