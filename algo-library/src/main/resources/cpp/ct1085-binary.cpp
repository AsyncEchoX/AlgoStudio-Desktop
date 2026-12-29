class Solution {
public:
    int maxDistance(vector<int>& pos, int m) { // @5
        int n = int(pos.size()); // @6
        sort(pos.begin(), pos.end()); // @7
        int span = pos[n - 1] - pos[0]; // @8
        int lo = 1; // @9
        int hi = span / (m - 1); // @10
        while (lo < hi) { // @11
            int mid = lo + (hi - lo + 1) / 2; // @12
            int last = pos[0]; // @13
            int count = 1; // @14
            for (int i = 1; i < n; ++i) { // @15
                if (pos[i] - last >= mid) { // @16
                    last = pos[i]; // @17
                    count += 1; // @18
                }
            }
            if (count >= m) { // @21
                lo = mid; // @22
            }
            else { // @24
                hi = mid - 1; // @25
            }
        }
        return lo; // @28
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=20,"数据尺寸无效。");
for(int x:a) in.range(x,1,1000000000);
int m=in.range(in.num(),2,20);
in.check(m<=int(a.size())&&set<int>(a.begin(),a.end()).size()==a.size(),"球数过多或位置重复。");
return s.maxDistance(a,m);
