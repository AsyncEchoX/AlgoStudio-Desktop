class Solution {
public:
    vector<int> rangeSums(vector<vector<int>>& a, vector<vector<int>>& ops) { // @5
        int m = int(a.size()); // @6
        int n = int(a[0].size()); // @7
        vector<int> out; // @8
        vector<vector<int>> bit(m + 1, vector<int>(n + 1)); // @9
        int size = m * n; // @10
        int count = int(ops.size()); // @11
        for (int step = 0; step < size + count; ++step) { // @12
            bool init = step < size; // @13
            if (init || ops[step - size][0] == 0) { // @14
                int r = init ? step / n : ops[step - size][1]; // @15
                int c = init ? step % n : ops[step - size][2]; // @16
                int value = init ? a[r][c] : ops[step - size][3]; // @17
                int delta = init ? value : value - a[r][c]; // @18
                a[r][c] = value; // @19
                int x = r + 1; // @20
                while (x <= m) { // @21
                    int y = c + 1; // @22
                    while (y <= n) { // @23
                        bit[x][y] += delta; // @24
                        y += y & -y; // @25
                    }
                    x += x & -x; // @27
                }
            }
            else { // @30
                const auto& p = ops[step - size]; // @31
                int total = 0; // @32
                for (int corner = 0; corner < 4; ++corner) { // @33
                    int x = corner < 2 ? p[3] + 1 : p[1]; // @34
                    int limit = corner % 2 == 0 ? p[4] + 1 : p[2]; // @35
                    int sign = (corner == 0 || corner == 3) ? 1 : -1; // @36
                    while (x > 0) { // @37
                        int y = limit; // @38
                        while (y > 0) { // @39
                            total += sign * bit[x][y]; // @40
                            y -= y & -y; // @41
                        }
                        x -= x & -x; // @43
                    }
                }
                out.push_back(total); // @46
            }
        }
        return out; // @49
    }
};
%%
auto a=in.grid(),ops=in.grid();
in.check(int(a.size()) >= 1 && int(a.size()) <= 6 && int(a[0].size()) <= 6 && int(ops.size()) <= 16 && (int(ops.size()) == 0 || int(ops[0].size()) == 5),"尺寸或操作数量无效。");
for(auto& row:a)for(int v:row)in.range(v,-1000000,1000000);

for(auto& p:ops){
in.check(p[1] >= 0 && p[1] < int(a.size()) && p[2] >= 0 && p[2] < int(a[0].size()) && ((p[0] == 0 && p[3] >= -1000000 && p[3] <= 1000000 && p[4] == 0) || (p[0] == 1 && p[3] >= p[1] && p[3] < int(a.size()) && p[4] >= p[2] && p[4] < int(a[0].size()))),"修改或查询操作无效。");
}
return s.rangeSums(a,ops);
