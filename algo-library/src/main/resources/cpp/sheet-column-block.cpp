class Solution {
public:
    string convertToTitle(int columnNumber) { // @5
        long long offset = static_cast<long long>(columnNumber) - 1; // @6
        long long block = 26LL; // @7
        while (offset >= block) { // @8
            offset -= block; // @9
            block *= 26; // @10
        }
        string out = string(); // @12
        while (block > 1) { // @13
            block /= 26; // @14
            int digitValue = static_cast<int>(offset / block); // @15
            out.push_back(char(static_cast<int>('A') + digitValue)); // @16
            offset %= block; // @17
        }
        return out; // @19
    }
};
%%
auto columnNumber = in.num();
in.check(columnNumber > 0, "列编号从 1 开始。"s);
return s.convertToTitle(columnNumber);
