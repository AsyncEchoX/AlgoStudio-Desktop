class Solution {
public:
    vector<int> fairCandySwap(vector<int>& alice, vector<int>& bob) { // @5
        int sumA = accumulate(alice.begin(),alice.end(),0); // @6
        int sumB = accumulate(bob.begin(),bob.end(),0); // @7
        int best = 101; // @8
        int other = 0; // @9
        for (int x : alice) { // @10
            for (int y : bob) { // @11
                if (x < best && sumA - x + y == sumB - y + x) { // @12
                    best = x; // @13
                    other = y; // @14
                }
            }
        }
        return {best,other}; // @18
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=18,"数据尺寸无效。");
for(int x:a) in.range(x,1,100);
auto b=in.ints();
in.check(int(b.size())>=1 && int(b.size())<=18,"数据尺寸无效。");
for(int x:b) in.range(x,1,100);
int d=accumulate(a.begin(),a.end(),0)-accumulate(b.begin(),b.end(),0);
bool ok=false; for(int u:a) for(int v:b) if(2*(u-v)==d) ok=true; in.check(d!=0 && ok,"需要可交换的不同总量。");
return s.fairCandySwap(a,b);
