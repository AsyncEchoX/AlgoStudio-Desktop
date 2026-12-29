class Solution {
public:
    bool makesquare(vector<int>& sticks) { // @5
        if (int(sticks.size()) < 4) { // @6
            return false; // @7
        }
        int total = 0; // @9
        for (int length : sticks) { // @10
            total += length; // @11
        }
        if (total % 4 != 0) { // @13
            return false; // @14
        }
        int side = total / 4; // @16
        sort(sticks.begin(), sticks.end()); // @17
        if (sticks[int(sticks.size()) - 1] > side) { // @18
            return false; // @19
        }
        unordered_set<int> failed = unordered_set<int>(); // @21
        bool ok = attach(sticks, side, 0, 0, failed); // @22
        return ok; // @23
    }

    bool attach(vector<int>& sticks, int side, int mask, int used, unordered_set<int>& failed) { // @26
        if (mask == (1 << int(sticks.size())) - 1) { // @27
            return true; // @28
        }
        if (failed.contains(mask)) { // @30
            return false; // @31
        }
        int previous = -1; // @33
        for (int i = int(sticks.size()) - 1; i > -1; --i) { // @34
            int bit = 1 << i; // @35
            bool skipStick = (mask & bit) != 0 || sticks[i] == previous || used + sticks[i] > side; // @36
            if (skipStick) { // @37
                continue; // @38
            }
            previous = sticks[i]; // @40
            int nextLen = (used + sticks[i]) % side; // @41
            bool done = attach(sticks, side, mask | bit, nextLen, failed); // @42
            if (done) { // @43
                return true; // @44
            }
            if (used == 0) { // @46
                break; // @47
            }
        }
        failed.insert(mask); // @50
        return false; // @51
    }
};
%%
auto sticks = in.ints();
in.check(0 <= int(sticks.size()) && int(sticks.size()) <= 15, "sticks 长度应在 0 到 15 之间。"s);
for (int item : sticks) {
    in.check(1 <= item && item <= 1000000, "sticks 每个值应在 1 至 1000000 之间。"s);
}
return s.makesquare(sticks);
