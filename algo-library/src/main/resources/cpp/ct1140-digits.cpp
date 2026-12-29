class Solution {
public:
    vector<int> selfDividingNumbers(int left, int right) { // @5
        vector<int> ans; // @6
        for (int x = left; x <= right; ++x) { // @7
            int rest = x; // @8
            bool ok = true; // @9
            while (rest > 0 && ok) { // @10
                int digit = rest % 10; // @11
                if (digit == 0 || x % digit != 0) { // @12
                    ok = false; // @13
                }
                rest /= 10; // @15
            }
            if (ok) { // @17
                ans.push_back(x); // @18
            }
        }
        return ans; // @21
    }
};
%%
int a=in.range(in.num(),1,10000);
int b=in.range(in.num(),1,10000);
in.check(a<=b,"左端不能大于右端。");
return s.selfDividingNumbers(a, b);
