class Solution {
public:
    string convertToTitle(int columnNumber) { // @5
        string out = string(); // @6
        while (columnNumber > 0) { // @7
            columnNumber -= 1; // @8
            int value = columnNumber % 26; // @9
            out.push_back(char(static_cast<int>('A') + value)); // @10
            columnNumber /= 26; // @11
        }
        string backward = out; // @13
        return string(backward.rbegin(), backward.rend()); // @14
    }
};
%%
auto columnNumber = in.num();
in.check(columnNumber > 0, "列编号从 1 开始。"s);
return s.convertToTitle(columnNumber);
