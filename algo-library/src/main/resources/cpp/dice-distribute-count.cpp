class Solution {
public:
    vector<double> dicesProbability(int n) { // @5
        vector<double> ways = vector<double>(1); // @6
        ways[0] = 1.0; // @7
        double total = 1.0; // @8
        for (int count = 1; count < n + 1; ++count) { // @9
            int length = 5 * count + 1; // @10
            vector<double> nxt = vector<double>(length); // @11
            for (int pos = 0; pos < int(ways.size()); ++pos) { // @12
                for (int face = 0; face < 6; ++face) { // @13
                    nxt[pos + face] += ways[pos]; // @14
                }
            }
            ways = nxt; // @17
            total *= 6.0; // @18
        }
        for (int i = 0; i < int(ways.size()); ++i) { // @20
            ways[i] = ways[i] / total; // @21
        }
        return ways; // @23
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 11, "n 取值为 1 至 11。"s);
auto prob=s.dicesProbability(n);
vector<string> valuesOut;
for(double xOut:prob){
    ostringstream item;
    item << fixed << setprecision(8) << xOut;
    valuesOut.push_back(item.str());
}
return valuesOut;
