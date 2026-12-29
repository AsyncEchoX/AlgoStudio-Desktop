class Solution {
public:
    bool canWinNim(int n) { // @5
        int rest = n % 4; // @6
        bool win = rest != 0; // @7
        return win; // @8
    }
};
%%
return s.canWinNim(in.range(in.num(),1,120));
