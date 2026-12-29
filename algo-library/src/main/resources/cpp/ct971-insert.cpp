class Solution {
public:
    vector<string> reorderLogFiles(vector<string>& logs) { // @5
        int n = logs.size(); // @6
        vector<string> letters; // @7
        vector<string> digits; // @8
        for (const auto& line:logs) { // @9
            int p = line.find(' '); // @10
            string body = line.substr(p+1); // @11
            if (body[0]<'a') { // @12
                digits.push_back(line); // @13
            } else { // @14
                int j = letters.size(); // @15
                while (j>0) { // @16
                    const string& prev = letters[j-1]; // @17
                    int cut = prev.find(' '); // @18
                    string old = prev.substr(cut+1); // @19
                    if (old<body || (old==body && prev.substr(0,cut)<=line.substr(0,p))) { // @20
                        break; // @21
                    }
                    j--; // @23
                }
                letters.insert(letters.begin()+j,line); // @25
            }
        }
        letters.insert(letters.end(),digits.begin(),digits.end()); // @28
        return letters; // @29
    }
};
%%
string raw=in.line();
vector<string> a;
regex rule("[a-z0-9]+( [a-z]+( [a-z]+)*| [0-9]+( [0-9]+)*)");
size_t start=0;
for(size_t i=0;i<=raw.size();i++){
    if(i==raw.size() || raw[i]==';'){
        auto x=raw.substr(start,i-start);
        in.check(x.size()<=64 && regex_match(x,rule),"日志须含标识和同类正文，使用单个空格。");
        a.push_back(x);
        start=i+1;
    }
}
in.check(a.size()<=15,"课堂至多 15 条日志。");
return s.reorderLogFiles(a);
