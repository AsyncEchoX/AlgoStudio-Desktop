class Solution {
public:
    int maxSatisfied(const vector<int>& customers,const vector<int>& grumpy,int minutes) { // @5
        int n = customers.size(); // @6
        int best = 0; // @7
        vector<int> all(n+1); // @8
        vector<int> happy(n+1); // @9
        for (int i=0;i<n;i++) { // @10
            all[i+1] = all[i]+customers[i]; // @11
            happy[i+1] = happy[i]+customers[i]*(1-grumpy[i]); // @12
        }
        for (int l=0;l+minutes<=n;l++) { // @14
            int r = l+minutes; // @15
            int score = happy[l]+(all[r]-all[l])+(happy[n]-happy[r]); // @16
            best = max(best,score); // @17
        }
        return best; // @19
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
