class Solution {
public:
    int findMaxConsecutiveOnes(const vector<int>& a) { // @5
        int best = 0; // @6
        int size = 0; // @7
        for (int x:a) { // @8
            size = x==1 ? size+1 : 0; // @9
            best=max(best,size); // @10
        }
        return best; // @12
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=80,"数量应为 1 至 80 项。");
for(int x:a) in.range(x,0,1);
return s.findMaxConsecutiveOnes(a);
