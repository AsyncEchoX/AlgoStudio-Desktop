class Solution {
public:
    struct NestedInteger { // @5
        NestedInteger(optional<int> x=nullopt):value(x) {} // @6
        optional<int> value; // @7
        vector<NestedInteger> parts; // @8
        bool isInteger() const { return value.has_value(); } // @9
        int getInteger() const { return value.value(); } // @10
        const vector<NestedInteger>& getList() const { return parts; } // @11
        void add(NestedInteger item) { parts.push_back(move(item)); } // @12
    };
    NestedInteger deserialize(const string& text) { // @14
        vector<NestedInteger> pending; // @15
        pending.emplace_back(); // @16
        int i=0; // @17
        while (i<int(text.size())) { // @18
            char ch=text[i]; // @19
            if (ch=='[') { // @20
                pending.emplace_back(); // @21
                i++; // @22
            } else if (ch==']') { // @23
                NestedInteger item=move(pending.back()); // @24
                pending.pop_back(); // 移走内容后删除空出的栈顶。
                pending.back().add(move(item)); // @25
                i++; // @26
            } else if (ch==',') { // @27
                i++; // @28
            } else { // @29
                int start=i; // @30
                if (ch=='-') { // @31
                    i++; // @32
                }
                while (i<int(text.size()) && isdigit(text[i])) { // @34
                    i++; // @35
                }
                int value=stoi(text.substr(start,i-start)); // @37
                pending.back().add(NestedInteger(value)); // @38
            }
        }
        return pending.back().getList().front(); // @41
    }
};
%%
string text=in.line();
int n=text.length();
in.check(n>0 && n<=80,"请输入长度至多 80 的嵌套整数。");
int nesting=0;
bool need=true;
for (int i=0;i<n;) {
    char ch=text[i];
    if(need) {
        if(ch=='[') {
            nesting++;
            i++;
        } else if(ch==']' && i>0 && text[i-1]=='[') {
            nesting--;
            need=false;
            i++;
        } else {
            if(ch=='-') i++;
            int start=i;
            int value=0;
            while(i<n && text[i]>='0' && text[i]<='9') {
                value=value*10+(text[i]-'0');
                in.range(value,0,1000000);
                i++;
            }
            in.check(i>start,"此处需要整数或列表。");
            need=false;
        }
    } else {
        in.check(nesting>0 && (ch==',' || ch==']'),"列表元素之间用逗号隔开，末尾用右方括号。");
        if(ch==',') need=true;
        else nesting--;
        i++;
    }
}
in.check(!need && nesting==0,"请补全列表。");
function<string(const Solution::NestedInteger&)> show=[&](const Solution::NestedInteger& x)->string {
    if(x.isInteger()) return to_string(x.getInteger());
    string out="[";
    for(const auto& item:x.getList()) {
        if(out.size()>1) out+=",";
        out+=show(item);
    }
    return out+"]";
};
return show(s.deserialize(text));
