class Solution {
public:
    string frequencySort(const string& text) { // @5
        vector<int> freq = vector<int>(128); // @6
        for (char ch : text) { // @7
            freq[static_cast<int>(ch)] += 1; // @8
        }
        priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> heap = priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>>(); // @10
        for (int code = 0; code < 128; ++code) { // @11
            if (freq[code] > 0) { // @12
                heap.push(vector<int>{-freq[code], code}); // @13
            }
        }
        string out = string(); // @16
        int size = int(heap.size()); // @17
        while (size > 0) { // @18
            vector<int> pair = heap.top(); // @19
            heap.pop(); // @20
            out.append(string(-pair[0], char(pair[1]))); // @21
            size -= 1; // @22
        }
        return out; // @24
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 60, "text 长度应在 0 到 60 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.frequencySort(text);
