class Solution {
public:
    u16string reverseWords(const u16string& url) { // @5
        u16string sep = u"%20"s; // @6
        vector<u16string> parts = vector<u16string>(); // @7
        int end = int(url.size()); // @8
        int p = end; // @9
        while (p >= 3) { // @10
            if (url.substr(p - 3, p - (p - 3)) == sep) { // @11
                if (p < end) { // @12
                    parts.push_back(url.substr(p, end - p)); // @13
                }
                p -= 3; // @15
                end = p; // @16
            } else { // @17
                p -= 1; // @18
            }
        }
        if (end > 0) { // @21
            parts.push_back(url.substr(0, end - 0)); // @22
        }
        return [&] { u16string text; for (int k = 0; k < int(parts.size()); ++k) { if (k) text += sep; text += parts[k]; } return text; }(); // @24
    }
};
%%
auto url = in.text();
in.check(0 <= int(url.size()) && int(url.size()) <= 80, "url 长度应在 0 到 80 之间。"s);
return s.reverseWords(url);
