class Solution {
public:
    bool lemonadeChange(const vector<int>& bills) { // @5
        int n = int(bills.size()); // @6
        int five = 0; // @7
        int ten = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            if (bills[i] == 5) { // @10
                ++five; // @11
            } else { // @12
                if (bills[i] == 10) { // @13
                    --five; // @14
                    ++ten; // @15
                } else { // @16
                    if (ten > 0) { // @17
                        --ten; // @18
                        --five; // @19
                    } else { // @20
                        five -= 3; // @21
                    }
                }
            }
            if (five < 0) { // @25
                return false; // @26
            }
        }
        return true; // @29
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,32);
for(int x:a) in.check(x==5||x==10||x==20,"面额必须为五、十或二十。");
return s.lemonadeChange(a);
