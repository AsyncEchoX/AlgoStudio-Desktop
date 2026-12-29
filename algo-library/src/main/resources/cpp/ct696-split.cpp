class Solution {
public:
    bool verifyPreorder(const vector<int>& a) { // @5
        int n = int(a.size()); // @6
        bool ok = visit(a,0,n); // @7
        return ok; // @8
    }
    bool visit(const vector<int>& a,int l,int r) { // @10
        if (r-l <= 1) { // @11
            return true; // @12
        }
        int m = l+1; // @14
        while (m < r && a[m] < a[l]) { // @15
            m++; // @16
        }
        for (int i = m; i < r; i++) { // @18
            if (a[i] < a[l]) { // @19
                return false; // @20
            }
        }
        bool ok = visit(a,l+1,m) && visit(a,m,r); // @23
        return ok; // @24
    }
};
%%
auto a=in.ints();
in.check(a.size()<=40,"至多 40 项。");
set<int> seen;
for(int x:a) in.check(seen.insert(in.range(x,1,10000)).second,"数值须互异。");
return s.verifyPreorder(a);
