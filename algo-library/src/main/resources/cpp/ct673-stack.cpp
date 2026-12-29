class Solution {
public:
    vector<int> mostCompetitive(const vector<int>& a,int k) { // @5
        int n = int(a.size()); // @6
        vector<int> out(k); // @7
        int size = 0; // @8
        for (int i = 0; i < n; i++) { // @9
            while (size > 0 && out[size-1] > a[i] && size-1+n-i >= k) { // @10
                size--; // @11
            }
            if (size < k) { // @13
                out[size] = a[i]; // @14
                size++; // @15
            }
        }
        return out; // @18
    }
};
%%
auto a=in.ints();
in.check(a.size()>=1 && a.size()<=60,"需要 1 至 60 项。");
for(int x:a) in.range(x,0,1000000000);
return s.mostCompetitive(a,in.range(in.num(),1,int(a.size())));
