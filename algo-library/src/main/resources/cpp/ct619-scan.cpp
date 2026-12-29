class Solution {
public:
    string entityParser(string text) { // @5
        vector<string> keys = {"&quot;", "&apos;", "&gt;", "&lt;", "&frasl;", "&amp;"}; // @6
        vector<char> values = {34, 39, 62, 60, 47, 38}; // @7
        string out; // @8
        int i = 0; // @9
        while (i < int(text.size())) { // @10
            int j = 0; // @11
            while (j < 6 && text.compare(i, keys[j].size(), keys[j]) != 0) { // @12
                j++; // @13
            }
            if (j < 6) { // @15
                out += values[j]; // @16
                i += int(keys[j].size()); // @17
            } else { // @18
                out += text[i]; // @19
                i++; // @20
            }
        }
        return out; // @23
    }
};
%%
string a=in.line();
in.check(a.size()<=80 && all_of(a.begin(),a.end(),[](unsigned char c){return c>=32 && c<=126;}),"请输入至多 80 个可打印 ASCII 字符。");
return s.entityParser(a);
