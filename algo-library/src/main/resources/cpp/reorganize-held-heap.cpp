class Solution {
public:
    string reorganizeString(const string& text) { // @5
        int n = int(text.size()); // @6
        vector<int> counts = vector<int>(26); // @7
        for (char ch : text) { // @8
            counts[static_cast<int>(ch) - static_cast<int>('a')] += 1; // @9
        }
        priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> heap = priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>>(); // @11
        for (int code = 0; code < 26; ++code) { // @12
            if (counts[code] > 0) { // @13
                heap.push(vector<int>{-counts[code], code}); // @14
            }
        }
        int last = -1; // @17
        string out = string(); // @18
        while (int(heap.size()) > 0) { // @19
            vector<int> pair = heap.top(); // @20
            heap.pop(); // @21
            int code = pair[1]; // @22
            out.push_back(char(static_cast<int>('a') + code)); // @23
            counts[code] -= 1; // @24
            if (last >= 0 && counts[last] > 0) { // @25
                heap.push(vector<int>{-counts[last], last}); // @26
            }
            last = code; // @28
        }
        if (int(out.size()) != n) { // @30
            return ""s; // @31
        }
        return string(out.begin(), out.end()); // @33
    }
};
%%
auto text = in.line();
in.check(1 <= int(text.size()) && int(text.size()) <= 50, "text 长度应在 1 到 50 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.reorganizeString(text);
