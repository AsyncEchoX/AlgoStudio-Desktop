class Solution {
public:
    int numOfWays(int n) { // @5
        int mod = 1000000007; // @6
        vector<vector<int>> colors(12, vector<int>(3)); // @7
        int count = 0; // @8
        for (int id = 0; id < 27; ++id) { // @9
            int x = id / 9; // @10
            int y = id / 3 % 3; // @11
            int z = id % 3; // @12
            if (x != y && y != z) { // @13
                colors[count][0] = x; // @14
                colors[count][1] = y; // @15
                colors[count][2] = z; // @16
                ++count; // @17
            }
        }
        vector<int> ways(count); // @20
        fill(ways.begin(), ways.end(), 1); // @21
        for (int r = 1; r < n; ++r) { // @22
            vector<int> next(count); // @23
            for (int a = 0; a < count; ++a) { // @24
                for (int b = 0; b < count; ++b) { // @25
                    if (colors[a][0] != colors[b][0] && colors[a][1] != colors[b][1] && colors[a][2] != colors[b][2]) { // @26
                        next[b] = (next[b] + ways[a]) % mod; // @27
                    }
                }
            }
            ways = next; // @31
        }
        int total = 0; // @33
        for (int i = 0; i < count; ++i) { // @34
            total = (total + ways[i]) % mod; // @35
        }
        return total; // @37
    }
};
%%
int a=in.range(in.num(),1,5000);
return s.numOfWays(a);
