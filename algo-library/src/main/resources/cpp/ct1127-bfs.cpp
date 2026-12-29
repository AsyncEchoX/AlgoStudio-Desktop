class Solution {
public:
    bool canReach(vector<int>& a, int start) { // @5
        int n = int(a.size()); // @6
        vector<int> seen(n); // @7
        deque<int> q; // @8
        seen[start] = 1; // @9
        q.push_back(start); // @10
        while (!q.empty()) { // @11
            int i = q.front(); q.pop_front(); // @12
            if (a[i] == 0) { // @13
                return true; // @14
            }
            for (int d = 0; d < 2; ++d) { // @16
                int j = d == 0 ? i - a[i] : i + a[i]; // @17
                if (j >= 0 && j < n && seen[j] == 0) { // @18
                    seen[j] = 1; // @19
                    q.push_back(j); // @20
                }
            }
        }
        return false; // @24
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数据尺寸无效。");
for(int x:a) in.range(x,0,39);
int start=in.range(in.num(),0,39);
in.check(start<int(a.size()),"起点越界。");for(int x:a)in.check(x<int(a.size()),"步长过大。");
return s.canReach(a,start);
