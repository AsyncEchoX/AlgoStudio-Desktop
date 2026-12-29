class Solution {
public:
    string customSortString(const string& order, const string& s) { // @5
        vector<int> freq(26); // @6
        for (char c : s) { // @7
            ++freq[c - 'a']; // @8
        }
        string sequence = order + "abcdefghijklmnopqrstuvwxyz"; // @10
        string out; // @11
        for (char c : sequence) { // @12
            int x = c - 'a'; // @13
            while (freq[x] > 0) { // @14
                out += c; // @15
                --freq[x]; // @16
            }
        }
        return out; // @19
    }
};
%%
auto order = in.line();
auto text = in.line();
in.range(int(order.size()), 1, 26);
in.range(int(text.size()), 1, 48);
for (char c : order + text) in.check('a' <= c && c <= 'z', "需要小写字母。");
in.check(set<char>(order.begin(), order.end()).size() == order.size(), "顺序串中不能有重复字母。");
return s.customSortString(order, text);
