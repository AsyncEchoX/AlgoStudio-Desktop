class Solution {
public:
    vector<int> mostCompetitive(const vector<int>& a,int k) { // @5
        int n = int(a.size()); // @6
        vector<int> out(k); // @7
        int start = 0; // @8
        for (int p = 0; p < k; p++) { // @9
            int end = n-k+p; // @10
            int best = start; // @11
            for (int i = start+1; i <= end; i++) { // @12
                if (a[i] < a[best]) { // @13
                    best = i; // @14
                }
            }
            out[p] = a[best]; // @17
            start = best+1; // @18
        }
        return out; // @20
    }
};
%%
auto a=in.ints();
in.check(a.size()>=1 && a.size()<=60,"需要 1 至 60 项。");
for(int x:a) in.range(x,0,1000000000);
return s.mostCompetitive(a,in.range(in.num(),1,int(a.size())));
