class Solution {
public:
    int hIndex(vector<int>& citations) { // @5
        sort(citations.begin(), citations.end()); // @6
        int h = 0; // @7
        for (int i = int(citations.size()) - 1; i > -1; --i) { // @8
            if (citations[i] < h + 1) { // @9
                break; // @10
            }
            h += 1; // @12
        }
        return h; // @14
    }
};
%%
auto citations = in.ints();
in.check(0 <= int(citations.size()) && int(citations.size()) <= 60, "citations 长度应在 0 到 60 之间。"s);
for (int item : citations) {
    in.check(0 <= item && item <= 1000000000, "citations 每个值应在 0 至 1000000000 之间。"s);
}
return s.hIndex(citations);
