class Solution {
public:
    vector<double> dicesProbability(int n) { // @5
        vector<double> ways = vector<double>(1); // @6
        ways[0] = 1.0; // @7
        double total = 1.0; // @8
        for (int count = 1; count < n + 1; ++count) { // @9
            int length = 5 * count + 1; // @10
            vector<double> nxt = vector<double>(length); // @11
            double window = 0.0; // @12
            for (int offset = 0; offset < int(nxt.size()); ++offset) { // @13
                if (offset < int(ways.size())) { // @14
                    window += ways[offset]; // @15
                }
                if (offset >= 6) { // @17
                    window -= ways[offset - 6]; // @18
                }
                nxt[offset] = window; // @20
            }
            ways = nxt; // @22
            total *= 6.0; // @23
        }
        for (int i = 0; i < int(ways.size()); ++i) { // @25
            ways[i] = ways[i] / total; // @26
        }
        return ways; // @28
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
