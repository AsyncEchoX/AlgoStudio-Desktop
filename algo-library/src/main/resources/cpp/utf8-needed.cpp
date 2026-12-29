class Solution {
public:
    bool validUtf8(vector<int>& bytesIn) { // @5
        int needed = 0; // @6
        for (int value : bytesIn) { // @7
            if (needed > 0) { // @8
                if (value >> 6 != 2) { // @9
                    return false; // @10
                }
                needed -= 1; // @12
                continue; // @13
            }
            if (value >> 7 == 0) { // @15
                continue; // @16
            }
            if (value >> 5 == 6) { // @18
                needed = 1; // @19
                continue; // @20
            }
            if (value >> 4 == 14) { // @22
                needed = 2; // @23
                continue; // @24
            }
            if (value >> 3 == 30) { // @26
                needed = 3; // @27
                continue; // @28
            }
            return false; // @30
        }
        return needed == 0; // @32
    }
};
%%
auto bytesIn = in.ints();
in.check(0 <= int(bytesIn.size()) && int(bytesIn.size()) <= 64, "bytesIn 长度应在 0 到 64 之间。"s);
for (int item : bytesIn) {
    in.check(0 <= item && item <= 255, "bytesIn 每个值应在 0 至 255 之间。"s);
}
return s.validUtf8(bytesIn);
