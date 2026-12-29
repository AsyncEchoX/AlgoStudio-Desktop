class Solution {
public:
    bool canWinNim(int n) { // @5
        vector<int> win(n + 1); // @6
        for (int i = 1; i <= n; ++i) { // @7
            for (int take = 1; take <= 3 && take <= i; ++take) { // @8
                if (!win[i - take]) { // @9
                    win[i] = true; // @10
                    break; // @11
                }
            }
        }
        return win[n]; // @15
    }
};
%%
return s.canWinNim(in.range(in.num(),1,120));
