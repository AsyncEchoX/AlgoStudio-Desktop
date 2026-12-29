class Solution {
public:
    int minDays(vector<int>& bloom, int m, int k) { // @5
        int n = int(bloom.size()); // @6
        if (m * k > n) { // @7
            return -1; // @8
        }
        int low = 1; // @10
        int high = *max_element(bloom.begin(),bloom.end()); // @11
        while (low < high) { // @12
            int day = (low + high) / 2; // @13
            int made = 0; // @14
            int run = 0; // @15
            for (int i = 0; i < n; ++i) { // @16
                if (bloom[i] <= day) { // @17
                    run += 1; // @18
                    if (run == k) { // @19
                        made += 1; // @20
                        run = 0; // @21
                    }
                }
                else { // @24
                    run = 0; // @25
                }
            }
            if (made >= m) { // @28
                high = day; // @29
            }
            else { // @31
                low = day + 1; // @32
            }
        }
        return low; // @35
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=18,"数据尺寸无效。");
for(int x:a) in.range(x,1,1000);
int m=in.range(in.num(),1,18);
int k=in.range(in.num(),1,18);
return s.minDays(a,m,k);
