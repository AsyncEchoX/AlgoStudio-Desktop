class Solution {
public:
    int maxNumberOfFamilies(int n, vector<vector<int>>& seats) { // @5
        int m = int(seats.size()); // @6
        unordered_map<int, int> blocked; // @7
        vector<int> order; // @8
        for (auto& p : seats) { // @9
            int row = p[0]; // @10
            int bit = 1 << (p[1] - 1); // @11
            if (!blocked.contains(row)) { // @12
                order.push_back(row); // @13
            }
            blocked[row] |= bit; // @15
        }
        int ans = 2 * (n - int(blocked.size())); // @17
        for (int row : order) { // @18
            int mask = blocked.at(row); // @19
            bool left = (mask & 30) == 0; // @20
            bool mid = (mask & 120) == 0; // @21
            bool right = (mask & 480) == 0; // @22
            if (left && right) { // @23
                ans += 2; // @24
            }
            else { // @26
                if (left || mid || right) { // @27
                    ans += 1; // @28
                }
            }
        }
        return ans; // @32
    }
};
%%
int n=in.range(in.num(),1,1000000000);
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=32 && (int(a.size())==0 || int(a[0].size())==2),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,1,1000000000);

set<pair<int,int>> seen;
for(auto& p:a)in.check(p[0]<=n && p[1]<=10 && seen.emplace(p[0],p[1]).second,"座位无效或重复。");


return s.maxNumberOfFamilies(n,a);
