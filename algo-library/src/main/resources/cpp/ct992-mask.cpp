class Solution {
public:
    double probabilityOfHeads(const vector<double>& prob, int target) { // @5
        int n = int(prob.size()); // @6
        int size = 1 << n; // @7
        double total = 0.0; // @8
        for (int mask = 0; mask < size; ++mask) { // @9
            int count = __builtin_popcount(mask); // @10
            if (count == target) { // @11
                double weight = 1.0; // @12
                for (int i = 0; i < n; ++i) { // @13
                    if ((mask & (1 << i)) != 0) { // @14
                        weight *= prob[i]; // @15
                    } else { // @16
                        weight *= 1.0 - prob[i]; // @17
                    }
                }
                total += weight; // @20
            }
        }
        return total; // @23
    }
};
%%
auto tokens = in.words();
in.range(int(tokens.size()),1,12);
vector<double> a;
for(const string& w : tokens){
    bool decimal = w.size() >= 3 && w.size() <= 8 && w[1] == '.' && w.find_first_not_of(w[0] == '1' ? "0" : "0123456789",2) == string::npos;
    in.check((w.size()==1 || decimal) && (w[0]=='0' || w[0]=='1'),"概率在零到一之间，小数最多六位。");
    a.push_back(stod(w));
}
return s.probabilityOfHeads(a,in.range(in.num(),0,int(a.size())));
