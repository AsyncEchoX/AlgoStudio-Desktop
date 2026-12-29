class Solution {
public:
    string minNumber(vector<int>& nums) { // @5
        vector<string> parts = vector<string>(); // @6
        for (int x : nums) { // @7
            string word = to_string(x); // @8
            int pos = int(parts.size()); // @9
            while (pos > 0 && word + parts[pos - 1] < parts[pos - 1] + word) { // @10
                pos -= 1; // @11
            }
            parts.insert(parts.begin() + pos, word); // @13
        }
        if (int(parts.size()) == 1) { // @15
            return parts[0]; // @16
        }
        return [&] { string text; for (int k = 0; k < int(parts.size()); ++k) { if (k) text += ""s; text += parts[k]; } return text; }(); // @18
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 36, "nums 长度应在 1 到 36 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 2147483647, "nums 每个值应在 0 至 2147483647 之间。"s);
}
return s.minNumber(nums);
