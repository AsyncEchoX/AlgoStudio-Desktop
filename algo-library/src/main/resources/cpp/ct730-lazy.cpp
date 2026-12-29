class Solution {
public:
    vector<int> excel(int h, int w, vector<vector<int>>& commands) { // @5
        int n = h * w; // @6
        vector<vector<int>> rules(n); // @7
        vector<int> out; // @8
        for (const auto& cmd : commands) { // @9
            int id = cmd[1]; // @10
            if (cmd[0] != 1) { // @11
                rules[id] = cmd; // @12
            }
            if (cmd[0] != 0) { // @14
                vector<int> value(n); // @15
                vector<int> done(n); // @16
                vector<int> cursor(n); // @17
                vector<int> stack; // @18
                stack.push_back(id); // @19
                while (!stack.empty()) { // @20
                    int u = stack.back(); // @21
                    if (!rules[u].empty() && rules[u][0] == 2 && cursor[u]+2 < int(rules[u].size())) { // @22
                        int v = rules[u][cursor[u] + 2]; // @23
                        if (done[v] == 0) { // @24
                            stack.push_back(v); // @25
                        }
                        else { // @27
                            value[u] += value[v]; // @28
                            cursor[u] += 1; // @29
                        }
                    }
                    else { // @32
                        if (!rules[u].empty() && rules[u][0] == 0) { // @33
                            value[u] = rules[u][2]; // @34
                        }
                        done[u] = 1; // @36
                        stack.pop_back(); // @37
                    }
                }
                out.push_back(value[id]); // @40
            }
        }
        return out; // @43
    }
};
%%
int h=in.range(in.num(),1,3), w=in.range(in.num(),1,3), q=in.range(in.num(),1,10), n=h*w;
vector<vector<int>> cmds,dep(n);
auto cell=[&](const string& z){
    in.check(regex_match(z,regex("[A-C][1-3]")) && z[0]-65<w && z[1]-49<h,"单元格无效。");
    return (z[1]-49)*w+z[0]-65;
};
for(int i=0;i<q;i++){
    auto p=in.words();
    in.check(p.size()>=2,"命令无效。");
    int op=p[0]=="set"?0:p[0]=="get"?1:p[0]=="sum"?2:-1, id=cell(p[1]);
    vector<int> row{op,id};
    if(op==0){
        in.check(p.size()==3 && regex_match(p[2],regex("-?[0-9]{1,3}")),"常量无效。");
        row.push_back(in.range(stoi(p[2]),-100,100));
    }else if(op==1){
        in.check(p.size()==2,"查询格式无效。");
    }else{
        in.check(op==2 && p.size()>=3 && p.size()<=5,"求和格式无效。");
        for(size_t j=2;j<p.size();j++){
            auto k=p[j].find(':');
            int a=cell(p[j].substr(0,k)),b=k==string::npos?a:cell(p[j].substr(k+1));
            in.check(a/w<=b/w && a%w<=b%w,"区域顺序无效。");
            for(int r=a/w;r<=b/w;r++) for(int c=a%w;c<=b%w;c++) row.push_back(r*w+c);
        }
    }
    cmds.push_back(row);
    if(op!=1) dep[id]=row;
    if(op==2){
        vector<bool> seen(n);
        deque<int> todo{id};
        while(!todo.empty()){
            int a=todo.front(); todo.pop_front();
            if(seen[a]) continue;
            seen[a]=true;
            if(!dep[a].empty() && dep[a][0]==2)
                for(size_t j=2;j<dep[a].size();j++){
                    int b=dep[a][j];
                    in.check(b!=id,"不允许循环引用。");
                    todo.push_back(b);
                }
        }
    }
}
return s.excel(h,w,cmds);
