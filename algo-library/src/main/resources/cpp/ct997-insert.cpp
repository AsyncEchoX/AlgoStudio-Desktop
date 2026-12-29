class Solution {
public:
    vector<string> generatePalindromes(const string& s) { // @5
        vector<string> out; // @6
        vector<int> freq(26); // @7
        for (char c:s) { // @8
            int i = c-'a'; // @9
            freq[i]++; // @10
        }
        string middle; // @12
        for (int i=0;i<26;i++) { // @13
            if (freq[i]%2==1) { // @14
                if (!middle.empty()) { // @15
                    return out; // @16
                }
                middle = string(1,char('a'+i)); // @18
            }
            freq[i] /= 2; // @20
        }
        set<string> parts; // @22
        parts.insert(""); // @23
        for (int i=0;i<26;i++) { // @24
            char c = char('a'+i); // @25
            for (int k=0;k<freq[i];k++) { // @26
                set<string> next; // @27
                for (const auto& word:parts) { // @28
                    for (int pos=0;pos<=int(word.size());pos++) { // @29
                        string x = word.substr(0,pos)+c+word.substr(pos); // @30
                        next.insert(x); // @31
                    }
                }
                parts = next; // @34
            }
        }
        for (const auto& left:parts) { // @37
            out.push_back(left+middle+string(left.rbegin(),left.rend())); // @38
        }
        return out; // @40
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=8 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 8 的小写字母串。");
return s.generatePalindromes(a);
