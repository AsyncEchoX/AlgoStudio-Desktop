class Solution {
public:
    vector<int> selfDividingNumbers(int left, int right) { // @5
        vector<int> ans; // @6
        for (int x = left; x <= right; ++x) { // @7
            string digits = to_string(x); // @8
            int multiple = 1; // @9
            bool ok = true; // @10
            for (int i = 0; i < int(digits.size()); ++i) { // @11
                int digit = digits[i] - '0'; // @12
                if (digit == 0) { // @13
                    ok = false; // @14
                } else { // @15
                    int a = multiple; // @16
                    int b = digit; // @17
                    while (b > 0) { // @18
                        int r = a % b; // @19
                        a = b; // @20
                        b = r; // @21
                    }
                    multiple = multiple / a * digit; // @23
                }
            }
            if (ok && x % multiple == 0) { // @26
                ans.push_back(x); // @27
            }
        }
        return ans; // @30
    }
};
%%
int a=in.range(in.num(),1,10000);
int b=in.range(in.num(),1,10000);
in.check(a<=b,"左端不能大于右端。");
return s.selfDividingNumbers(a, b);
