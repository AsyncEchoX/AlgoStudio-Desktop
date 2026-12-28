class Solution {
public:
    int rand10() { // @5
        int group = 7; // @6
        while (group == 7) { // @7
            group = rand7(); // @8
        }
        int offset = group % 2 == 1 ? 0 : 5; // @10
        int slot = 7; // @11
        while (slot > 5) { // @12
            slot = rand7(); // @13
        }
        return offset + slot; // @15
    }
    vector<int> draws; // @17
    int at = 0; // @18
    int rand7() { // @19
        if (at == int(draws.size())) throw invalid_argument("请补充 rand7 的返回值"); // @20
        return draws[at++]; // @21
    }
};
%%
s.draws=in.ints();
for(int d:s.draws) in.range(d,1,7);
return s.rand10();
