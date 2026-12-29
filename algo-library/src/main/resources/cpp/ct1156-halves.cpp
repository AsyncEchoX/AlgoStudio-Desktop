class Solution {
public:
    int tallestBillboard(const vector<int>& rods) { // @5
        int n = int(rods.size()); // @6
        int sum = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            sum += rods[i]; // @9
        }
        int width = 2 * sum + 1; // @11
        vector<vector<int>> table(2, vector<int>(width)); // @12
        int mid = n / 2; // @13
        for (int part = 0; part < 2; ++part) { // @14
            for (int j = 0; j < width; ++j) { // @15
                table[part][j] = -1; // @16
            }
            int l = 0; // @18
            int r = mid; // @19
            if (part == 1) { // @20
                l = mid; // @21
                r = n; // @22
            }
            int size = 1; // @24
            for (int i = l; i < r; ++i) { // @25
                size *= 3; // @26
            }
            for (int code = 0; code < size; ++code) { // @28
                int state = code; // @29
                int left = 0; // @30
                int right = 0; // @31
                for (int i = l; i < r; ++i) { // @32
                    int choice = state % 3; // @33
                    state /= 3; // @34
                    if (choice == 1) { // @35
                        left += rods[i]; // @36
                    }
                    if (choice == 2) { // @38
                        right += rods[i]; // @39
                    }
                }
                int index = sum + left - right; // @42
                table[part][index] = max(table[part][index], left); // @43
            }
        }
        int best = 0; // @46
        for (int d = -sum; d <= sum; ++d) { // @47
            int a = table[0][sum + d]; // @48
            int b = table[1][sum - d]; // @49
            if (a >= 0 && b >= 0) { // @50
                best = max(best, a + b); // @51
            }
        }
        return best; // @54
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,14);
for(int z:a) in.range(z,1,1000);
in.check(accumulate(a.begin(),a.end(),0)<=5000,"总长度不超过五千。");
return s.tallestBillboard(a);
