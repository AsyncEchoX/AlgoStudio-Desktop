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
        string half(s.size()/2,' '); // @22
        int size = visit(freq,half,0,middle,out); // @23
        return out; // @24
    }
    int visit(vector<int>& freq,string& half,int p,const string& middle,vector<string>& out) { // @26
        if (p==int(half.size())) { // @27
            string left = half; // @28
            out.push_back(left+middle+string(left.rbegin(),left.rend())); // @29
            return out.size(); // @30
        }
        for (int i=0;i<26;i++) { // @32
            if (freq[i]>0) { // @33
                freq[i]--; // @34
                half[p] = char('a'+i); // @35
                visit(freq,half,p+1,middle,out); // @36
                freq[i]++; // @37
            }
        }
        return out.size(); // @40
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=8 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 8 的小写字母串。");
return s.generatePalindromes(a);
