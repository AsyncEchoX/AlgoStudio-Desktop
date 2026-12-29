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
        int error = 0; // @15
        int count = 0; // @16
        for (int i = 0; i < n; ++i) { // @17
            error += frac[i]; // @18
            if (frac[i] > 0) { // @19
                ++count; // @20
            }
        }
        if (need < 0 || need > count) { // @23
            return "-1"; // @24
        }
        sort(frac.begin(), frac.end()); // @26
        for (int i = n - 1; i >= n - need; --i) { // @27
            error += 1000 - 2 * frac[i]; // @28
        }
        string digits = to_string(error + 1000); // @30
        string tail = digits.substr(digits.size() - 3); // @31
        return to_string(error / 1000) + "." + tail; // @32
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
