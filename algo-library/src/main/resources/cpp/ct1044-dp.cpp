class Solution {
public:
    string minimizeError(const vector<string>& prices, int target) { // @5
        int n = int(prices.size()); // @6
        vector<int> frac(n); // @7
        int need = target; // @8
        for (int i = 0; i < n; ++i) { // @9
            string price = prices[i]; // @10
            int dot = int(price.size()) - 4; // @11
            need -= stoi(price.substr(0, dot)); // @12
            frac[i] = stoi(price.substr(dot + 1)); // @13
        }
        if (need < 0 || need > n) { // @15
            return "-1"; // @16
        }
        int inf = 1000000; // @18
        vector<int> dp(need + 1); // @19
        for (int j = 1; j <= need; ++j) { // @20
            dp[j] = inf; // @21
        }
        for (int i = 0; i < n; ++i) { // @23
            for (int j = need; j >= 0; --j) { // @24
                int down = dp[j] + frac[i]; // @25
                int up = inf; // @26
                if (j > 0 && frac[i] > 0) { // @27
                    up = dp[j - 1] + 1000 - frac[i]; // @28
                }
                dp[j] = min(down, up); // @30
            }
        }
        int error = dp[need]; // @33
        if (error >= inf) { // @34
            return "-1"; // @35
        }
        string digits = to_string(error + 1000); // @37
        string tail = digits.substr(digits.size() - 3); // @38
        return to_string(error / 1000) + "." + tail; // @39
    }
};
%%
auto a=in.words();
in.range(int(a.size()),1,48);
for(const string& w:a){
    bool ok=w.size()>=5 && w.size()<=7 && w[w.size()-4]=='.' && w.substr(0,w.size()-4).find_first_not_of("0123456789")==string::npos && w.substr(w.size()-3).find_first_not_of("0123456789")==string::npos;
    in.check(ok || w=="1000.000","价格范围为零至一千，固定三位小数。");
}
return s.minimizeError(a,in.range(in.num(),0,48000));
