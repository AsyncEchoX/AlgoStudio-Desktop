class Solution {
public:
    bool canReach(vector<int>& a, int start) { // @5
        int n = int(a.size()); // @6
        vector<int> good(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            if (a[i] == 0) { // @9
                good[i] = 1; // @10
            }
        }
        for (int round = 1; round < n; ++round) { // @13
            bool changed = false; // @14
            for (int i = 0; i < n; ++i) { // @15
                int l = i - a[i]; // @16
                int r = i + a[i]; // @17
                if (good[i] == 0 && ((l >= 0 && good[l] == 1) || (r < n && good[r] == 1))) { // @18
                    good[i] = 1; // @19
                    changed = true; // @20
                }
            }
            if (!changed) { // @23
                break; // @24
            }
        }
        return good[start] == 1; // @27
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数据尺寸无效。");
for(int x:a) in.range(x,0,39);
int start=in.range(in.num(),0,39);
in.check(start<int(a.size()),"起点越界。");for(int x:a)in.check(x<int(a.size()),"步长过大。");
return s.canReach(a,start);
