class Solution {
public:
    bool oneEditAway(const u16string& first, const u16string& second) { // @5
        int endA = int(first.size()); // @6
        int endB = int(second.size()); // @7
        if (std::abs(endA - endB) > 1) { // @8
            return false; // @9
        }
        int left = 0; // @11
        while (left < endA && left < endB && first[left] == second[left]) { // @12
            left += 1; // @13
        }
        while (endA > left && endB > left && first[endA - 1] == second[endB - 1]) { // @15
            endA -= 1; // @16
            endB -= 1; // @17
        }
        return endA - left <= 1 && endB - left <= 1; // @19
    }
};
%%
auto first = in.text();
auto second = in.text();
in.check(0 <= int(first.size()) && int(first.size()) <= 64, "first 长度应在 0 到 64 之间。"s);
in.check(0 <= int(second.size()) && int(second.size()) <= 64, "second 长度应在 0 到 64 之间。"s);
return s.oneEditAway(first, second);
