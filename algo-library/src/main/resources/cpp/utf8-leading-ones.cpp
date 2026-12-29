class Solution {
public:
    bool validUtf8(vector<int>& bytesIn) { // @5
        int i = 0; // @6
        while (i < int(bytesIn.size())) { // @7
            int mask = 128; // @8
            int ones = 0; // @9
            while (mask > 0 && (bytesIn[i] & mask) != 0) { // @10
                ones += 1; // @11
                mask = mask >> 1; // @12
            }
            if (ones == 0) { // @14
                i += 1; // @15
                continue; // @16
            }
            if (ones == 1 || ones > 4 || i + ones > int(bytesIn.size())) { // @18
                return false; // @19
            }
            for (int j = i + 1; j < i + ones; ++j) { // @21
                if ((bytesIn[j] & 192) != 128) { // @22
                    return false; // @23
                }
            }
            i += ones; // @26
        }
        return true; // @28
    }
};
%%
auto bytesIn = in.ints();
in.check(0 <= int(bytesIn.size()) && int(bytesIn.size()) <= 64, "bytesIn 长度应在 0 到 64 之间。"s);
for (int item : bytesIn) {
    in.check(0 <= item && item <= 255, "bytesIn 每个值应在 0 至 255 之间。"s);
}
return s.validUtf8(bytesIn);
