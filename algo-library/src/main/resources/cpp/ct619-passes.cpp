class Solution {
public:
    string entityParser(string text) { // @5
        vector<string> keys = {"&quot;", "&apos;", "&gt;", "&lt;", "&frasl;", "&amp;"}; // @6
        vector<char> values = {34, 39, 62, 60, 47, 38}; // @7
        for (int j = 0; j < 6; j++) { // @8
            string key = keys[j]; // @9
            string rebuilt; // 收集本轮输出。
            size_t pos = 0; // 指向未消费部分。
            size_t hit; // 保存实体位置。
            while ((hit = text.find(key, pos)) != string::npos) { // 找到下一个完整实体。
                rebuilt.append(text, pos, hit - pos); // 先复制普通文本。
                rebuilt += values[j]; // 再写替换字符。
                pos = hit + key.size(); // 跳过实体。
            } // 结束本轮查找。
            text = rebuilt + text.substr(pos); // @10
        }
        return text; // @12
    }
};
%%
string a=in.line();
in.check(a.size()<=80 && all_of(a.begin(),a.end(),[](unsigned char c){return c>=32 && c<=126;}),"请输入至多 80 个可打印 ASCII 字符。");
return s.entityParser(a);
