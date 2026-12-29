class Solution {
public:
    vector<int> prisonAfterNDays(vector<int>& cells, int days) { // @5
        int n = int(cells.size()); // @6
        unordered_map<int,int> seen; // @7
        int day = 0; // @8
        int remaining = days; // @9
        while (remaining > 0) { // @10
            int mask = 0; // @11
            for (int i = 0; i < n; ++i) { // @12
                mask |= cells[i] << i; // @13
            }
            if (seen.count(mask) > 0) { // @15
                int period = day - seen.at(mask); // @16
                remaining %= period; // @17
            }
            else { // @19
                seen[mask] = day; // @20
            }
            if (remaining == 0) { // @22
                break; // @23
            }
            vector<int> nextCells(n); // @25
            for (int i = 1; i < n - 1; ++i) { // @26
                if (cells[i - 1] == cells[i + 1]) { // @27
                    nextCells[i] = 1; // @28
                }
            }
            cells.swap(nextCells); // @31
            day += 1; // @32
            remaining -= 1; // @33
        }
        return cells; // @35
    }
};
%%
auto cells=in.ints();
in.check(int(cells.size())>=8 && int(cells.size())<=8,"数据尺寸无效。");
for(int x:cells) in.range(x,0,1);
int days=in.range(in.num(),1,1000000000);
return s.prisonAfterNDays(cells,days);
