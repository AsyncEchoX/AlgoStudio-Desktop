class Solution {
public:
    bool canIWin(int maxChoosableInteger, int desiredTotal) { // @5
        int n = maxChoosableInteger; // @6
        if (desiredTotal <= n) { // @7
            return true; // @8
        }
        if (n * (n + 1) / 2 < desiredTotal) { // @10
            return false; // @11
        }
        int size = 1 << n; // @13
        vector<int> sum(size); // @14
        vector<int> status(size); // @15
        vector<int> left(size); // @16
        deque<int> queue; // @17
        for (int mask = 0; mask < size; ++mask) { // @18
            if (mask > 0) { // @19
                int j = countr_zero(unsigned(mask)); // @20
                sum[mask] = sum[mask & (mask - 1)] + j + 1; // @21
            }
            left[mask] = n - popcount(unsigned(mask)); // @23
            if (sum[mask] >= desiredTotal) { // @24
                status[mask] = -1; // @25
                queue.push_back(mask); // @26
            }
        }
        while (!queue.empty() && status[0] == 0) { // @29
            int mask = queue.front(); queue.pop_front(); // @30
            for (int j = 0; j < n; ++j) { // @31
                int prev = mask & ~(1 << j); // @32
                if (prev != mask && status[prev] == 0) { // @33
                    if (status[mask] < 0) { // @34
                        status[prev] = 1; // @35
                    } else { // @36
                        --left[prev]; // @37
                        if (left[prev] == 0) { // @38
                            status[prev] = -1; // @39
                        }
                    }
                    if (status[prev] != 0) { // @42
                        queue.push_back(prev); // @43
                    }
                }
            }
        }
        return status[0] == 1; // @48
    }
};
%%
int a=in.range(in.num(),1,12);
int b=in.range(in.num(),0,300);
return s.canIWin(a, b);
