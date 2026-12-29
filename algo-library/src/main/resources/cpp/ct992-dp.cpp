class Solution {
public:
    double probabilityOfHeads(const vector<double>& prob, int target) { // @5
        int n = int(prob.size()); // @6
        vector<double> dp(target + 1); // @7
        dp[0] = 1.0; // @8
        for (int i = 0; i < n; ++i) { // @9
            double p = prob[i]; // @10
            for (int j = min(target, i + 1); j >= 1; --j) { // @11
                double tails = dp[j] * (1.0 - p); // @12
                double heads = dp[j - 1] * p; // @13
                dp[j] = tails + heads; // @14
            }
            dp[0] *= 1.0 - p; // @16
        }
        return dp[target]; // @18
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
