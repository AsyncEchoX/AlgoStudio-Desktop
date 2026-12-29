class Solution {
public:
    string removeDuplicates(const string& text, int k) { // @5
        vector<char> buffer = vector<char>(text.begin(), text.end()); // @6
        vector<int> count = vector<int>(int(text.size())); // @7
        int size = 0; // @8
        for (char ch : text) { // @9
            buffer[size] = ch; // @10
            count[size] = size > 0 && buffer[size - 1] == ch ? count[size - 1] + 1 : 1; // @11
            size += 1; // @12
            if (count[size - 1] == k) { // @13
                size -= k; // @14
            }
        }
        vector<char> valid = vector<char>(buffer.begin() + 0, buffer.begin() + size); // @17
        return string(valid.begin(), valid.end()); // @18
    }
};
%%
auto text = in.line();
auto k = in.num();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(2 <= k && k <= 100, "k 取值为 2 至 100。"s);
return s.removeDuplicates(text, k);
