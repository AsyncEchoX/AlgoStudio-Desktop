class Solution {
public:
    u16string reverseWords(const u16string& url) { // @5
        u16string sep = u"%20"s; // @6
        vector<u16string> chunks = [&] { vector<u16string> items; size_t pos = 0, end; while ((end = url.find(sep, pos)) != u16string::npos) { items.push_back(url.substr(pos, end-pos)); pos = end+sep.size(); } items.push_back(url.substr(pos)); return items; }(); // @7
        vector<u16string> parts = vector<u16string>(); // @8
        for (u16string token : chunks) { // @9
            if (int(token.size()) > 0) { // @10
                parts.push_back(token); // @11
            }
        }
        reverse(parts.begin(), parts.end()); // @14
        return [&] { u16string text; for (int k = 0; k < int(parts.size()); ++k) { if (k) text += sep; text += parts[k]; } return text; }(); // @15
    }
};
%%
auto url = in.text();
in.check(0 <= int(url.size()) && int(url.size()) <= 80, "url 长度应在 0 到 80 之间。"s);
return s.reverseWords(url);
