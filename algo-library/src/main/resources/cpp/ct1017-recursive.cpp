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
        vector<int> pos{0}; // @15
        NestedInteger root=visit(text,pos); // @16
        return root; // @17
    }
    NestedInteger visit(const string& text, vector<int>& pos) { // @19
        int start=pos[0]; // @20
        if (text[start]!='[') { // @21
            int sign=1; // @22
            if (text[start]=='-') { // @23
                sign=-1; // @24
                pos[0]++; // @25
            }
            int value=0; // @27
            while (pos[0]<int(text.size()) && isdigit(text[pos[0]])) { // @28
                value=value*10+(text[pos[0]]-'0'); // @29
                pos[0]++; // @30
            }
            return NestedInteger(value*sign); // @32
        }
        NestedInteger group; // @34
        pos[0]++; // @35
        while (text[pos[0]]!=']') { // @36
            NestedInteger item=visit(text,pos); // @37
            group.add(move(item)); // @38
            if (text[pos[0]]==',') { // @39
                pos[0]++; // @40
            }
        }
        pos[0]++; // @43
        return group; // @44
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
