class Solution {
public:
    int rand10() { // @5
        while (true) { // @6
            int row = rand7() - 1; // @7
            int col = rand7() - 1; // @8
            int x = row * 7 + col; // @9
            if (x < 40) { // @10
                return x % 10 + 1; // @11
            }
        }
    }
    vector<int> draws; // @15
    int at = 0; // @16
    int rand7() { // @17
        if (at == int(draws.size())) throw invalid_argument("请补充 rand7 的返回值"); // @18
        return draws[at++]; // @19
    }
};
%%
s.draws=in.ints();
for(int d:s.draws) in.range(d,1,7);
return s.rand10();
