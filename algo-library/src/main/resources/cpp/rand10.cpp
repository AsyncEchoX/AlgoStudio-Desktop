class Solution {
public:
    int rand10() { // @5
        int size = 1, x = 0; // @6
        while (true) { // @7
            int d = rand7() - 1; // @8
            x = x * 7 + d; // @9
            size *= 7; // @10
            int usable = size - size % 10; // @11
            if (x < usable) { // @12
                return x % 10 + 1; // @13
            }
            x -= usable; // @15
            size -= usable; // @16
        }
    }

    vector<int> draws; // @20
    int at = 0; // @21
    int rand7() { // @22
        if (at == int(draws.size())) throw invalid_argument("请补充 rand7 的返回值"); // @23
        return draws[at++]; // @24
    }
};
%%
s.draws=in.ints();
for(int d:s.draws) in.range(d,1,7);
return s.rand10();
