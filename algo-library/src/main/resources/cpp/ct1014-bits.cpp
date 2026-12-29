class Solution {
public:
    vector<int> prisonAfterNDays(vector<int>& cells, int days) { // @5
        int n = int(cells.size()); // @6
        int mask = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            mask |= cells[i] << i; // @9
        }
        int steps = 1 + (days - 1) % 14; // @11
        for (int d = 0; d < steps; ++d) { // @12
            int diff = (mask << 1) ^ (mask >> 1); // @13
            mask = (diff ^ 126) & 126; // @14
        }
        vector<int> out(n); // @16
        for (int i = 0; i < n; ++i) { // @17
            out[i] = (mask >> i) & 1; // @18
        }
        return out; // @20
    }
};
%%
auto cells=in.ints();
in.check(int(cells.size())>=8 && int(cells.size())<=8,"数据尺寸无效。");
for(int x:cells) in.range(x,0,1);
int days=in.range(in.num(),1,1000000000);
return s.prisonAfterNDays(cells,days);
