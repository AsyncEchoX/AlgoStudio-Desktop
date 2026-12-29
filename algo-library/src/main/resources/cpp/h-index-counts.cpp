class Solution {
public:
    int hIndex(vector<int>& citations) { // @5
        int n = int(citations.size()); // @6
        vector<int> bucket = vector<int>(n + 1); // @7
        for (int x : citations) { // @8
            int index = std::min(x, n); // @9
            bucket[index] += 1; // @10
        }
        int count = 0; // @12
        for (int h = n; h > 0; --h) { // @13
            count += bucket[h]; // @14
            if (count >= h) { // @15
                return h; // @16
            }
        }
        return 0; // @19
    }
};
%%
auto citations = in.ints();
in.check(0 <= int(citations.size()) && int(citations.size()) <= 60, "citations 长度应在 0 到 60 之间。"s);
for (int item : citations) {
    in.check(0 <= item && item <= 1000000000, "citations 每个值应在 0 至 1000000000 之间。"s);
}
return s.hIndex(citations);
