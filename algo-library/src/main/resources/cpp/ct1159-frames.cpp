class Solution {
public:
    vector<int> exclusiveTime(int n, vector<string>& logs) { // @5
        int t = int(logs.size()); // @6
        vector<int> ans(n); // @7
        vector<int> start(t); // @8
        vector<int> child(t); // @9
        int top = 0; // @10
        for (const auto& entry : logs) { // @11
            auto x = entry.find(':'), y = entry.rfind(':'); vector<string> p = {entry.substr(0,x),entry.substr(x+1,y-x-1),entry.substr(y+1)}; // @12
            int id = stoi(p[0]); // @13
            int time = stoi(p[2]); // @14
            if (p[1] == "start") { // @15
                start[top] = time; // @16
                child[top] = 0; // @17
                top += 1; // @18
            }
            else { // @20
                top -= 1; // @21
                int span = time - start[top] + 1; // @22
                ans[id] += span - child[top]; // @23
                if (top > 0) { // @24
                    child[top - 1] += span; // @25
                }
            }
        }
        return ans; // @29
    }
};
%%
int n=in.range(in.num(),1,16);auto logs=in.words();
in.check(int(logs.size()) >= 2 && int(logs.size()) <= 40,"日志数量无效。");
vector<int> stack;int next=0,prev=-1;
for(auto& s0:logs){in.check(regex_match(s0,regex("[0-9]{1,2}:(start|end):[0-9]{1,10}")),"日志格式无效。");auto i=s0.find(':'),j=s0.rfind(':');vector<string> p={s0.substr(0,i),s0.substr(i+1,j-i-1),s0.substr(j+1)};
int id=in.range(stoi(p[0]),0,n-1);long long stamp=stoll(p[2]);in.check(stamp<=1000000000,"时间戳过大。");int time=in.range(int(stamp),next,1000000000);


if(p[1]=="start"){in.check(prev<time,"同刻重复开始。");stack.push_back(id);next=time;prev=time;}



else{in.check(!stack.empty()&&stack.back()==id,"调用不匹配。");stack.pop_back();next=time+1;}}


in.check(stack.empty(),"有调用尚未返回。");
return s.exclusiveTime(n,logs);
