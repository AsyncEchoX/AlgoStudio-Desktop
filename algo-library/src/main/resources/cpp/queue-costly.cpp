class Solution {
public:
    struct MyQueue { // @5
        stack<int> data; // @6
        stack<int> temp; // @7
        void push(int x) { // @8
            while (!data.empty()) { // @9
                int old = data.top(); data.pop(); // @10
                temp.push(old); // @11
            }
            data.push(x); // @13
            while (!temp.empty()) { // @14
                int old = temp.top(); temp.pop(); // @15
                data.push(old); // @16
            }
        }
        int pop() { // @19
            int x = data.top(); data.pop(); // @20
            return x; // @21
        }
        int peek() { // @23
            return data.top(); // @24
        }
        bool empty() { // @26
            return data.empty(); // @27
        }
    };
    vector<string> simulate(const vector<string>& ops) { // @30
        MyQueue q; // @31
        vector<string> ans; // @32
        for (int i = 0; i < int(ops.size()); i++) { // @33
            const string& cmd = ops[i]; // @34
            if (cmd == "push") { // @35
                q.push(stoi(ops[++i])); // @36
            } else if (cmd == "pop") { // @37
                ans.push_back(to_string(q.pop())); // @38
            } else if (cmd == "peek") { // @39
                ans.push_back(to_string(q.peek())); // @40
            } else { // @41
                ans.push_back(q.empty() ? "true" : "false"); // @42
            }
        }
        return ans; // @45
    }
};
%%
auto a=in.words();
in.check(a.size()<=64,"最多 64 个词元");
int count=0;
for(int i=0;i<int(a.size());i++){
    string cmd=a[i];
    if(cmd=="push"){in.check(++i<int(a.size()),"缺少参数"); in.integer(a[i]); count++;}
    else if(cmd=="pop" || cmd=="peek"){in.check(count>0,"空队列"); if(cmd=="pop") count--;}
    else in.check(cmd=="empty","未知指令");
}
return s.simulate(a);
