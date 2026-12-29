class Solution {
public:
    vector<int> partitionLabels(const u16string& text) { // @5
        vector<int> ans = vector<int>(); // @6
        int start = 0; // @7
        int end = 0; // @8
        for (int i = 0; i < int(text.size()); ++i) { // @9
            int j = int(text.size()) - 1; // @10
            while (j > end && text[j] != text[i]) { // @11
                j -= 1; // @12
            }
            end = std::max(end, j); // @14
            if (i == end) { // @15
                ans.push_back(i - start + 1); // @16
                start = i + 1; // @17
            }
        }
        return ans; // @20
    }
};
%%
auto text = in.text();
in.check(0 <= int(text.size()) && int(text.size()) <= 128, "text 长度应在 0 到 128 之间。"s);
return s.partitionLabels(text);
