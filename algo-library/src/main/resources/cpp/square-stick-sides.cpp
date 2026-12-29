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
        vector<int> sides = vector<int>(4); // @21
        bool ok = place(sticks, int(sticks.size()) - 1, side, sides); // @22
        return ok; // @23
    }

    bool place(vector<int>& sticks, int pos, int side, vector<int>& sides) { // @26
        if (pos < 0) { // @27
            return true; // @28
        }
        unordered_set<int> tried = unordered_set<int>(); // @30
        for (int i = 0; i < 4; ++i) { // @31
            bool skipSide = tried.contains(sides[i]) || sides[i] + sticks[pos] > side; // @32
            if (skipSide) { // @33
                continue; // @34
            }
            tried.insert(sides[i]); // @36
            sides[i] += sticks[pos]; // @37
            bool done = place(sticks, pos - 1, side, sides); // @38
            if (done) { // @39
                return true; // @40
            }
            sides[i] -= sticks[pos]; // @42
        }
        return false; // @44
    }
};
%%
auto sticks = in.ints();
in.check(0 <= int(sticks.size()) && int(sticks.size()) <= 15, "sticks 长度应在 0 到 15 之间。"s);
for (int item : sticks) {
    in.check(1 <= item && item <= 1000000, "sticks 每个值应在 1 至 1000000 之间。"s);
}
return s.makesquare(sticks);
