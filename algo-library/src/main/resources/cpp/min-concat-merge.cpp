class Solution {
public:
    string minNumber(vector<int>& nums) { // @5
        vector<string> parts = vector<string>(); // @6
        vector<string> buffer = vector<string>(); // @7
        for (int x : nums) { // @8
            parts.push_back(to_string(x)); // @9
            buffer.push_back(""s); // @10
        }
        mergeSort(parts, buffer, 0, int(parts.size())); // @12
        return [&] { string text; for (int k = 0; k < int(parts.size()); ++k) { if (k) text += ""s; text += parts[k]; } return text; }(); // @13
    }

    void mergeSort(vector<string>& parts, vector<string>& buffer, int low, int high) { // @16
        if (high - low <= 1) { // @17
            return; // @18
        }
        int mid = (low + high) / 2; // @20
        mergeSort(parts, buffer, low, mid); // @21
        mergeSort(parts, buffer, mid, high); // @22
        int i = low; // @23
        int j = mid; // @24
        for (int k = low; k < high; ++k) { // @25
            if (i < mid && (j == high || parts[i] + parts[j] <= parts[j] + parts[i])) { // @26
                buffer[k] = parts[i]; // @27
                i += 1; // @28
            } else { // @29
                buffer[k] = parts[j]; // @30
                j += 1; // @31
            }
        }
        for (int k = low; k < high; ++k) { // @34
            parts[k] = buffer[k]; // @35
        }
        return; // @37
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 36, "nums 长度应在 1 到 36 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 2147483647, "nums 每个值应在 0 至 2147483647 之间。"s);
}
return s.minNumber(nums);
