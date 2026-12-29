class Solution {
public:
    int evaluate(const string& text) { // @5
        string spaced; // 为括号分隔预留文本。
        for (char c : text) { // 逐字符分隔括号。
            if (c=='(' || c==')') spaced += " "+string(1,c)+" "; // 让括号独立成词。
            else spaced += c; // 保留其他字符。
        } // 完成分词准备。
        istringstream input(spaced); // 按空格读取各词。
        vector<string> tokens; // @6
        string token; // 暂存当前词。
        while (input >> token) tokens.push_back(token); // 保存全部词。
        int n = int(tokens.size()); // @7
        vector<string> op(n+1); // @8
        vector<string> key(n+1); // @9
        vector<long long> left(n+1); // @10
        vector<unordered_map<string,long long>> env; // @11
        env.push_back({}); // @12
        int d = 0; // @13
        long long value = 0; // @14
        for (int i = 0; i < n; i++) { // @15
            string t = tokens[i]; // @16
            if (t=="(") { // @17
                d++; // @18
                op[d] = tokens[i+1]; // @19
                key[d] = ""; // @20
                env.push_back(env.back()); // @21
            } else if (i > 0 && tokens[i-1]=="(") { // @22
                continue; // @23
            } else if (d>0 && op[d]=="let" && key[d].empty() && isalpha(t[0]) && tokens[i+1]!=")") { // @24
                key[d] = t; // @25
            } else { // @26
                if (t==")") { // @27
                    if (op[d]!="let") { // @28
                        value = op[d]=="add" ? left[d]+value : left[d]*value; // @29
                        if (value < INT_MIN || value > INT_MAX) { // @30
                            throw invalid_argument("数值越界"); // @31
                        }
                    }
                    env.pop_back(); // @34
                    d--; // @35
                } else { // @36
                    value = isalpha(t[0]) ? env.back().at(t) : stoi(t); // @37
                }
                if (d>0 && !key[d].empty()) { // @39
                    env.back()[key[d]] = value; // @40
                    key[d] = ""; // @41
                } else if (d>0 && op[d]!="let" && tokens[i+1]!=")") { // @42
                    left[d] = value; // @43
                }
            }
        }
        return int(value); // @47
    }
};
%%
auto text=in.line();
in.check(!text.empty() && text.size()<=180 && text.find_first_not_of("- abcdefghijklmnopqrstuvwxyz0123456789()")==string::npos,"仅支持 1 至 180 个表达式字符。");
vector<vector<string>> frames(1);
string spaced;
for(char x:text) { if(x=='(' || x==')') spaced+=" "+string(1,x)+" "; else spaced+=x; }
istringstream input(spaced);
string t;
auto name=[](const string& x){return !x.empty() && x[0]>='a' && x[0]<='z' && x.find_first_not_of("abcdefghijklmnopqrstuvwxyz0123456789")==string::npos;};
while(input>>t){
    if(t=="(") frames.push_back({});
    else if(t==")"){
        in.check(frames.size()>1 && !frames.back().empty(),"括号不匹配或空表达式。");
        auto a=frames.back();
        frames.pop_back();
        if(a[0]=="let"){
            in.check(a.size()>=4 && a.size()%2==0,"let 需要绑定和返回式。");
            for(size_t i=1;i+1<a.size();i+=2) in.check(name(a[i]),"绑定名无效。");
        }else in.check((a[0]=="add" || a[0]=="mult") && a.size()==3,"二元表达式无效。");
        frames.back().push_back("#");
    }else{
        if(t=="add" || t=="mult" || t=="let") in.check(frames.size()>1 && frames.back().empty(),"关键字不能作变量。");
        else if(!name(t)) in.integer(t);
        frames.back().push_back(t);
    }
}
in.check(frames.size()==1 && frames.back().size()==1,"需要一个完整表达式。");
return s.evaluate(text);
