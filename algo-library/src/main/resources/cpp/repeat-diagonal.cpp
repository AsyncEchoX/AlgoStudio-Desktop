class Solution {
public:
    int findLength(vector<int>& a, vector<int>& b) { // @5
        int m = int(a.size()), n = int(b.size()); // @6
        int best = 0; // @7
        for (int delta = 1 - n; delta < m; delta++) { // @8
            int i = max(0, delta), j = max(0, -delta); // @9
            int len = 0; // @10
            while (i < m && j < n) { // @11
                len = a[i] == b[j] ? len + 1 : 0; // @12
                if (len > best) { // @13
                    best = len; // @14
                }
                i++; // @16
                j++; // @17
            }
        }
        return best; // @20
    }
};
%%
auto a=in.ints(), b=in.ints();
for(const auto& x:{a,b}){in.check(x.size()<=64,"每行最多 64 项");for(int v:x)in.range(v,0,100);}
return s.findLength(a,b);
