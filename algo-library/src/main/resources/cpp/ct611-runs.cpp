class Solution {
public:
    int totalFruit(const vector<int>& fruits) { // @5
        if (int(fruits.size()) == 0) { // @6
            return 0; // @7
        }
        int last = fruits[0]; // @9
        int other = last; // @10
        int run = 0; // @11
        int size = 0; // @12
        int best = 0; // @13
        for (int ch : fruits) { // @14
            if (ch == last || ch == other) { // @15
                size += 1; // @16
            } else { // @17
                size = run + 1; // @18
            }
            if (ch == last) { // @20
                run += 1; // @21
            } else { // @22
                other = last; // @23
                last = ch; // @24
                run = 1; // @25
            }
            best = std::max(best, size); // @27
        }
        return best; // @29
    }
};
%%
auto a=in.ints();
in.check(a.size()<=60,"至多 60 项。");
for(int x:a) in.range(x,0,100000);
return s.totalFruit(a);
