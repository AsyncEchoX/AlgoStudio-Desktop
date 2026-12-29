class Solution {
public:
    int maxNumberOfFamilies(int n, vector<vector<int>>& seats) { // @5
        int m = int(seats.size()); // @6
        sort(seats.begin(), seats.end()); // @7
        int ans = 2 * n; // @8
        int i = 0; // @9
        while (i < m) { // @10
            int row = seats[i][0]; // @11
            bool left = true; // @12
            bool mid = true; // @13
            bool right = true; // @14
            while (i < m && seats[i][0] == row) { // @15
                int x = seats[i][1]; // @16
                if (x >= 2 && x <= 5) { // @17
                    left = false; // @18
                }
                if (x >= 4 && x <= 7) { // @20
                    mid = false; // @21
                }
                if (x >= 6 && x <= 9) { // @23
                    right = false; // @24
                }
                i += 1; // @26
            }
            if (left == false || right == false) { // @28
                ans -= 1; // @29
                if (left == false && mid == false && right == false) { // @30
                    ans -= 1; // @31
                }
            }
        }
        return ans; // @35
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
