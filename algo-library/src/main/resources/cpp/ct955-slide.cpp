class Solution {
public:
    int maxSatisfied(const vector<int>& customers,const vector<int>& grumpy,int minutes) { // @5
        int n = customers.size(); // @6
        int best = 0; // @7
        int base = 0, gain = 0; // @8
        for (int i=0;i<n;i++) { // @9
            if (grumpy[i]==0) { // @10
                base += customers[i]; // @11
            } else { // @12
                gain += customers[i]; // @13
            }
            if (i>=minutes && grumpy[i-minutes]==1) { // @15
                gain -= customers[i-minutes]; // @16
            }
            if (i+1>=minutes) { // @18
                best = max(best,gain); // @19
            }
        }
        return base+best; // @22
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=30,"数量应为 1 至 30 项。");
for(int x:a) in.range(x,0,1000);
auto b=in.ints();
in.check(a.size()==b.size(),"两行必须等长。");
for(int y:b) in.range(y,0,1);
return s.maxSatisfied(a,b,in.range(in.num(),1,int(a.size())));
