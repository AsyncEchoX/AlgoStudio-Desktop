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
        vector<int> pos(1); // @7
        unordered_map<string,int> env; // @8
        int result = visit(tokens,pos,env); // @9
        return result; // @10
    }
    int visit(const vector<string>& tokens,vector<int>& pos,const unordered_map<string,int>& env) { // @12
        string t = tokens[pos[0]]; // @13
        pos[0]++; // @14
        if (t!="(") { // @15
            int atom = isalpha(t[0]) ? env.at(t) : stoi(t); // @16
            return atom; // @17
        }
        string op = tokens[pos[0]]; // @19
        pos[0]++; // @20
        long long value; // @21
        if (op=="let") { // @22
            auto local = env; // @23
            while (isalpha(tokens[pos[0]][0]) && tokens[pos[0]+1]!=")") { // @24
                string key = tokens[pos[0]]; // @25
                pos[0]++; // @26
                int bound = visit(tokens,pos,local); // @27
                local[key] = bound; // @28
            }
            value = visit(tokens,pos,local); // @30
        } else { // @31
            long long a = visit(tokens,pos,env); // @32
            long long b = visit(tokens,pos,env); // @33
            value = op=="add" ? a+b : a*b; // @34
            if (value < INT_MIN || value > INT_MAX) { // @35
                throw invalid_argument("数值越界"); // @36
            }
        }
        pos[0]++; // @39
        return int(value); // @40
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
