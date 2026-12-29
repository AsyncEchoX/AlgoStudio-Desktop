class Solution {
public:
    int numberOfDays(int year, int month) { // @5
        int idx = month - 1; // @6
        vector<int> starts(2); // @7
        for (int i = 0; i < 2; ++i) { // @8
            int y = year + (idx + i) / 12; // @9
            int m = (idx + i) % 12 + 1; // @10
            if (m < 3) { // @11
                y -= 1; // @12
                m += 12; // @13
            }
            m -= 3; // @15
            int years = y * 365 + y / 4 - y / 100 + y / 400; // @16
            int offset = (153 * m + 2) / 5; // @17
            starts[i] = years + offset; // @18
        }
        return starts[1] - starts[0]; // @20
    }
};
%%
int year=in.range(in.num(),1583,9999);
int month=in.range(in.num(),1,12);
return s.numberOfDays(year,month);
