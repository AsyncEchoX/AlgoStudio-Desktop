class Solution {
public:
    bool isValidSerialization(const string& preorder) { // @5
        vector<string> items = [&] { vector<string> parts; size_t start = 0; for (size_t end = 0; end <= preorder.size(); ++end) if (end == preorder.size() || preorder[end] == ","s[0]) { parts.push_back(preorder.substr(start, end - start)); start = end + 1; } return parts; }(); // @6
        vector<string> stack = vector<string>(); // @7
        for (const auto& item : items) { // @8
            stack.push_back(item); // @9
            while (int(stack.size()) >= 3) { // @10
                int n = int(stack.size()); // @11
                bool notLeaf = stack[n - 3] == "#"s || stack[n - 2] != "#"s || stack[n - 1] != "#"s; // @12
                if (notLeaf) { // @13
                    break; // @14
                }
                stack.pop_back(); // @16
                stack.pop_back(); // @17
                stack.pop_back(); // @18
                stack.push_back("#"s); // @19
            }
        }
        return int(stack.size()) == 1 && stack[0] == "#"s; // @22
    }
};
%%
auto preorder = in.line();
in.check(1 <= int(preorder.size()) && int(preorder.size()) <= 150, "preorder 长度应在 1 到 150 之间。"s);
for (char symbol : preorder) {
    in.check("0123456789#,-"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
vector<string> cellsIn = [&] { vector<string> parts; size_t start = 0; for (size_t end = 0; end <= preorder.size(); ++end) if (end == preorder.size() || preorder[end] == ","s[0]) { parts.push_back(preorder.substr(start, end - start)); start = end + 1; } return parts; }();
in.check(int(cellsIn.size()) <= 48, "至多 48 项。"s);
for (const auto& cellIn : cellsIn) {
    if (cellIn != "#"s) {
        in.check(int(cellIn.size()) > 0, "逗号之间不能留空。"s);
        int leftIn = cellIn[0] == '-' ? 1 : 0;
        in.check(1 <= int(cellIn.size()) - leftIn && int(cellIn.size()) - leftIn <= 9, "请输入一至九位整数或空标记。"s);
        for (int jIn = leftIn; jIn < int(cellIn.size()); ++jIn) {
            in.check('0' <= cellIn[jIn] && cellIn[jIn] <= '9', "每个非空节点必须写为整数。"s);
        }
    }
}
return s.isValidSerialization(preorder);
