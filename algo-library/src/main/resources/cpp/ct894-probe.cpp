class Solution {
public:
    vector<string> restore(vector<string>& urls, vector<int>& requests) { // @5
        int n = int(urls.size()); // @6
        vector<string> table(53); // @7
        vector<string> codes(n); // @8
        for (int i = 0; i < n; ++i) { // @9
            codes[i] = encode(urls[i], table); // @10
        }
        vector<string> out; // @12
        for (int i : requests) { // @13
            string restored = decode(codes[i], table); // @14
            out.push_back(restored); // @15
        }
        return out; // @17
    }
    string encode(const string& url, vector<string>& table) { // @19
        int slot = 0; // @20
        int width = int(url.size()); // @21
        for (int j = 0; j < width; ++j) { // @22
            slot = (slot * 31 + url[j]) % 53; // @23
        }
        while (!table[slot].empty() && table[slot] != url) { // @25
            slot = (slot + 1) % 53; // @26
        }
        table[slot] = url; // @28
        string prefix = "http:" "/" "/t/"; // @29
        return prefix + to_string(slot); // @30
    }
    string decode(const string& code, const vector<string>& table) { // @32
        int start = int(code.rfind('/')) + 1; // @33
        int slot = stoi(code.substr(start)); // @34
        return table[slot]; // @35
    }
};
%%
auto u=in.words();auto r=in.ints();
in.check(int(u.size()) >= 1 && int(u.size()) <= 24 && int(r.size()) <= 32,"网址或请求数量无效。");
for(auto& x:u)in.check(x.size()<=80 && regex_match(x,regex("https?:[/][/][A-Za-z0-9]+([.-][A-Za-z0-9]+)*(/[A-Za-z0-9_./?=&-]*)?")),"网址格式无效。");
for(int x:r)in.range(x,0,int(u.size())-1);
return s.restore(u,r);
